"""Consolidate the two explicitly selected conditional contests without editing survivors."""
import json
import sys
from pathlib import Path

import audit_codeforces_contest_names as a

OUT = Path(__file__).resolve().parents[1] / 'data/contest_merge_725886_725883'
KEEP, REMOVE = '725886', '725883'


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def main():
    if (OUT / 'delete_started.json').exists():
        raise RuntimeError('Deletion was already attempted; inspect the saved response and live state.')
    sources = json.loads((OUT / 'source_manifests.json').read_text(encoding='utf-8'))
    source_hash = lambda p: next(f['source_sha256'] for f in p['fields'] if f['name'] == 'problemQuery')
    kept = {source_hash(p): p for p in sources[KEEP]}
    assert len(kept) == 10 and len(sources[REMOVE]) == 4
    mapping = []
    for old in sources[REMOVE]:
        new = kept[source_hash(old)]
        fields = lambda p: [f for f in p['fields'] if f['name'] != 'index']
        if old['name'] != new['name'] or fields(old) != fields(new):
            raise RuntimeError('Duplicate source has different configuration.')
        mapping.append(dict(removed_index=old['index'], kept_index=new['index'], name=new['name'],
                            source_sha256=source_hash(new)))
    target = a.work_target()
    snapshots = {}
    for identifier in [KEEP, REMOVE]:
        a.navigate(target, '/gym/edit/' + identifier)
        snapshots[identifier] = a.snapshot(target)
        original = json.loads((a.OUT / f'after_{identifier}.json').read_text(encoding='utf-8'))
        if a.configuration_changes(original, snapshots[identifier]):
            raise RuntimeError('Contest changed since name audit.')
        save(f'before_{identifier}.json', snapshots[identifier])
    inventory = a.evaluate(a.READ_LISTS)
    save('before_inventory.json', inventory)
    if any(r['id'] == REMOVE and not r['deleted'] for r in inventory['group']):
        raise RuntimeError('Source was added to a group; preserve membership before consolidating.')
    save('plan.json', dict(keep=KEEP, remove=REMOVE, retained_problem_count=10, duplicates=mapping,
                           method='Keep existing complete contest; soft-delete the fully redundant smaller contest.'))
    # This is the same native, reversible delete form exposed by Codeforces.
    expression = r'''(async()=>{
      if(location.pathname!='/gym/edit/725883'||!document.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Wrong contest/account');
      const f=[...document.forms].find(f=>f.querySelector('input[name=action][value=deleteContest]'));
      if(!f)throw Error('Native delete form absent');
      const body=new URLSearchParams();for(const[k,v]of new FormData(f))if(typeof v==='string')body.append(k,v);
      if(body.get('action')!=='deleteContest')throw Error('Unexpected delete action');
      const csrf=Codeforces.getCsrfToken();body.set('csrf_token',csrf);
      const r=await fetch('/gym/edit/725883',{method:'POST',credentials:'same-origin',body,headers:{'X-Csrf-Token':csrf}});
      const d=new DOMParser().parseFromString(await r.text(),'text/html');d.querySelectorAll('script,style').forEach(e=>e.remove());
      return JSON.stringify({status:r.status,path:new URL(r.url).pathname,title:d.title,
        errors:[...d.querySelectorAll('.error,[class*="error-for__"]')].map(e=>e.textContent.trim()).filter(Boolean)});
    })()'''
    save('delete_started.json', dict(keep=KEEP, remove=REMOVE, duplicates_verified=True))
    response = json.loads(a.on_target(target, expression))
    save('delete_response.json', response)
    if response['status'] != 200 or response['errors'] or response['path'] != '/mashups':
        raise RuntimeError('Delete response needs inspection; do not repeat deletion blindly.')
    a.navigate(target, '/gym/edit/' + KEEP)
    after = a.snapshot(target)
    save('after_725886.json', after)
    if after != snapshots[KEEP]:
        raise RuntimeError('Retained contest differs from its complete pre-deletion snapshot.')
    # Compare live source identities and all per-problem controls after deletion.
    expression = r'''(async()=>{
      const before=BEFORE,checked=[];
      const digest=async s=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)))].map(x=>x.toString(16).padStart(2,'0')).join('');
      for(const expected of before){
        const r=await fetch(expected.editLink,{credentials:'same-origin'});
        const d=new DOMParser().parseFromString(await r.text(),'text/html');
        const f=[...d.forms].find(f=>f.querySelector('[name=problemQuery]'));
        if(!r.ok||!f)throw Error('Retained source unavailable');
        const fields=[];
        for(const e of [...f.elements].filter(e=>e.name&&!/csrf|token|password|_tta|ftaa|bfaa/i.test(e.name))){
          const v={name:e.name,type:e.type,value:e.value,checked:e.checked};
          if(e.name==='problemQuery'){delete v.value;v.source_sha256=await digest(e.value);v.problem_slug=e.value.replace(/\/$/,'').split('/').pop();}
          fields.push(v);
        }
        checked.push({index:expected.index,unchanged:JSON.stringify(fields)===JSON.stringify(expected.fields)});
      }
      return JSON.stringify(checked);
    })()'''.replace('BEFORE', json.dumps(sources[KEEP], ensure_ascii=False))
    checks = json.loads(a.on_target(target, expression))
    save('source_verification.json', checks)
    if len(checks) != 10 or not all(c['unchanged'] for c in checks):
        raise RuntimeError('Retained problem configuration differs.')
    inventory = a.evaluate(a.READ_LISTS)
    save('final_inventory.json', inventory)
    removed = next(r for r in inventory['mashups'] if r['id'] == REMOVE)
    surviving = next(r for r in inventory['mashups'] if r['id'] == KEEP)
    if not removed['deleted'] or surviving['deleted']:
        raise RuntimeError('Final active/deleted membership differs.')
    initial_active = {r['id']: r for r in json.loads((OUT / 'before_inventory.json').read_text(encoding='utf-8'))['mashups'] if r['owned'] and not r['deleted']}
    final_active = {r['id']: r for r in inventory['mashups'] if r['owned'] and not r['deleted']}
    if set(final_active) != set(initial_active) - {REMOVE}:
        raise RuntimeError('Unexpected inventory change.')
    for identifier, row in final_active.items():
        if row != initial_active[identifier]:
            raise RuntimeError('Unrelated contest inventory changed: ' + identifier)
    result = dict(verified=True, keep=KEEP, removed=REMOVE, retained_problems=10, duplicate_problems=4,
                  duplicate_mapping=mapping, settings_unchanged=True, all_surviving_sources_unchanged=True,
                  other_active_contests_unchanged=True, removed_contest_restorable=True,
                  preexisting_statement_issue='Codeforces reports English statements unavailable; statements and sources were not modified.')
    save('completed.json', result)
    a.command(target, 'Target.closeTarget', dict(targetId=target))
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
