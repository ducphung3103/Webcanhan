"""Repair three confirmed corrupted alternate contest names, preserving all other fields."""
import json
import sys

import audit_codeforces_contest_names as a
from recheck_contest_names import OUT

FIXES = {
    '638465': ('Đề thi chọn Đội tuyển HSGQG tỉnh Tiền Giang - Đồng Thaacute;p',
               'Đề thi chọn Đội tuyển HSGQG tỉnh Tiền Giang - Đồng Tháp'),
    '638243': ('Học trograve; con rugrave;a', 'Học trò con rùa'),
    '581110': ('HSG Tỉnh Đồng Nai (bảng khocirc;ng chuyecirc;n)',
               'HSG Tỉnh Đồng Nai (bảng không chuyên)'),
}


def save(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


def main():
    if (OUT / 'completed.json').exists() or (OUT / 'write_started.json').exists():
        raise RuntimeError('This repair was already attempted; inspect live state rather than repeating it.')
    names = json.loads((OUT / 'live_names.json').read_text(encoding='utf-8'))
    indexed = {row['id']: row for row in names['rows']}
    for identifier, (old, new) in FIXES.items():
        if indexed[identifier]['russianName'] != old:
            raise RuntimeError('Alternate name changed since inspection: ' + identifier)
    plan = [dict(id=identifier, field='russianName', before=old, after=new)
            for identifier, (old, new) in FIXES.items()]
    save('plan.json', dict(checked=names['active_checked'], changes=plan))
    target = a.work_target()
    completed = []
    for item in plan:
        identifier = item['id']
        a.navigate(target, '/gym/edit/' + identifier)
        before = a.snapshot(target)
        original_names = {f['name']: f['value'] for f in before['fields']
                          if f['name'] in ('englishName', 'russianName')}
        if original_names['russianName'] != item['before'] or original_names['englishName'] != indexed[identifier]['englishName']:
            raise RuntimeError('Unexpected concurrent edit: ' + identifier)
        save('before_' + identifier + '.json', before)
        save('write_started.json', dict(id=identifier, previous_completed=completed))
        expression = r'''(async()=>{
          if(location.pathname!=='/gym/edit/CONTEST_ID'||!document.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Wrong contest/account');
          const f=[...document.forms].find(f=>f.querySelector('[name=contestEditFormSubmitted]'));
          const body=new URLSearchParams();for(const[k,v]of new FormData(f))if(typeof v==='string')body.append(k,v);
          if(body.get('russianName')!==OLD_NAME||!body.get('clientTimezoneOffset'))throw Error('Unexpected name/timezone');
          body.set('russianName',NEW_NAME);
          const csrf=Codeforces.getCsrfToken();body.set('csrf_token',csrf);
          const r=await fetch(new URL(f.getAttribute('action')||location.href,location.href).href,
            {method:'POST',credentials:'same-origin',body,headers:{'X-Csrf-Token':csrf},signal:AbortSignal.timeout(60000)});
          const d=new DOMParser().parseFromString(await r.text(),'text/html');d.querySelectorAll('script,style').forEach(e=>e.remove());
          return JSON.stringify({status:r.status,stillEditForm:!!d.querySelector('[name=contestEditFormSubmitted]'),
            errors:[...d.querySelectorAll('.error,[class*="error-for__"]')].map(e=>e.textContent.trim()).filter(Boolean)});
        })()'''.replace('CONTEST_ID', identifier).replace('OLD_NAME', json.dumps(item['before'], ensure_ascii=False)).replace('NEW_NAME', json.dumps(item['after'], ensure_ascii=False))
        response = json.loads(a.on_target(target, expression))
        save('response_' + identifier + '.json', response)
        if response['status'] != 200 or response['stillEditForm'] or response['errors']:
            raise RuntimeError('Save not confirmed: ' + identifier)
        a.navigate(target, '/gym/edit/' + identifier)
        after = a.snapshot(target)
        save('after_' + identifier + '.json', after)
        # Compare every recorded field, including English name, dates and timezone.
        expected = json.loads(json.dumps(before))
        for field in expected['fields']:
            if field['name'] == 'russianName':
                field['value'] = item['after']
        if expected != after:
            changed = [f['name'] for f, g in zip(expected['fields'], after['fields']) if f != g]
            raise RuntimeError('Unexpected post-save change: ' + identifier + ' ' + str(changed))
        completed.append(dict(item, problems=len(after['problems']), all_other_fields_unchanged=True))
        save('progress.json', dict(completed=completed))
        print(json.dumps(dict(id=identifier, russianName=item['after'], verified=True), ensure_ascii=False), flush=True)
    inventory = a.evaluate(a.READ_LISTS)
    save('final_inventory.json', inventory)
    initial = json.loads((OUT / 'inventory.json').read_text(encoding='utf-8'))
    stable = lambda rows: [(r['id'], r['name'], r['deleted'], r['owned'], r['editLink']) for r in rows]
    if stable(initial['mashups']) != stable(inventory['mashups']) or stable(initial['group']) != stable(inventory['group']):
        raise RuntimeError('Unexpected contest membership or primary name change.')
    save('completed.json', dict(verified=True, checked=names['active_checked'], corrected=len(completed),
                               changes=completed, primary_names_and_membership_unchanged=True))
    a.command(target, 'Target.closeTarget', dict(targetId=target))
    print(json.dumps(dict(checked=names['active_checked'], corrected=len(completed), verified=True)), flush=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
