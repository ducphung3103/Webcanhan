"""Read live editable contest names in both language fields without changing settings."""
import json
import sys
import argparse
import re
from pathlib import Path

import audit_codeforces_contest_names as a

OUT = Path(__file__).resolve().parents[1] / 'data/contest_name_recheck_2026-10-21'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--final', action='store_true', help='Save final verification separately from the original inspection.')
    args = parser.parse_args()
    prefix = 'final_' if args.final else ''
    inventory = a.evaluate(a.READ_LISTS)
    OUT.mkdir(exist_ok=True)
    (OUT / (prefix + 'inventory.json')).write_text(json.dumps(inventory, ensure_ascii=False, indent=2), encoding='utf-8')
    active = [r for r in inventory['mashups'] if not r['deleted'] and r['editLink']]
    expression = r'''(async()=>{
      const contests=CONTESTS,rows=[];
      for(let offset=0;offset<contests.length;offset+=3){
        rows.push(...await Promise.all(contests.slice(offset,offset+3).map(async row=>{
          try{
          const r=await fetch(row.editLink,{credentials:'same-origin',signal:AbortSignal.timeout(40000)});
          const d=new DOMParser().parseFromString(await r.text(),'text/html');
          if(!r.ok)throw Error('HTTP '+r.status);
          if(!d.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Unexpected account/page');
          const f=[...d.forms].find(f=>f.querySelector('[name=contestEditFormSubmitted]'));
          if(!f)throw Error('No editable form: '+row.id);
          return {id:row.id,list_name:row.name,englishName:f.querySelector('[name=englishName]')?.value,
            russianName:f.querySelector('[name=russianName]')?.value,
            duration:f.querySelector('[name=duration]')?.value,
            visibility:f.querySelector('[name=visibility]')?.value};
          }catch(e){return {id:row.id,error:e.name+': '+e.message};}
        })));
      }
      const r=await fetch('/mashups',{credentials:'same-origin',signal:AbortSignal.timeout(40000)});
      const d=new DOMParser().parseFromString(await r.text(),'text/html');
      const pages=[...d.querySelectorAll('.pagination a[href],a[href*="/mashups/page/"]')].map(e=>e.getAttribute('href'));
      return JSON.stringify({rows,pagination:[...new Set(pages)]});
    })()'''.replace('CONTESTS', json.dumps(active, ensure_ascii=False))
    data = a.evaluate(expression)
    data['read_errors'] = [row for row in data['rows'] if row.get('error')]
    for row in data['rows']:
        if row.get('error'):
            continue
        row['encoding_errors'] = [key for key in ['list_name', 'englishName', 'russianName']
                                  if a.decode_name(row[key]) != row[key] or
                                  re.search(r'(?<!&)[AEIOUYaeiouy](?:acute|grave|circ|tilde|uml);', row[key])]
    data['active_checked'] = len(data['rows'])
    data['deleted_skipped'] = sum(r['deleted'] for r in inventory['mashups'])
    (OUT / (prefix + 'live_names.json')).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(data, ensure_ascii=False, indent=2), flush=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
