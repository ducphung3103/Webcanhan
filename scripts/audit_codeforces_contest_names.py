"""Audit owned active Codeforces mashup names and apply explicitly reviewed fixes."""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
from pathlib import Path

import requests
import websocket

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/contest_name_audit_2026-10-21'
OWNER = 'DeruckLoveNewTechnology'
GROUP = 'cHYZzIqli0'
WORK_TARGET = ROOT / '.tmp/contest_name_audit_target.json'
SPELLING_FIXES = {
    '653566': ('Đề thị chọn HSG lớp 10 Đồng Nai (20h30 - 23h30)', 'Đề thi chọn HSG lớp 10 Đồng Nai (20h30 - 23h30)'),
    '614196': ('Kiểm tra hẻ (giờ quỷ)', 'Kiểm tra hè (giờ quỷ)'),
}


def decode_name(value):
    for _ in range(4):
        decoded = html.unescape(value)
        if decoded == value:
            return value
        value = decoded
    return value


def evaluate(expression):
    response = requests.get('http://127.0.0.1:9222/json/list', timeout=10)
    response.raise_for_status()
    pages = [p for p in response.json() if p.get('type') == 'page' and p.get('url', '').startswith('https://codeforces.com/')]
    if not pages:
        raise RuntimeError('No Codeforces tab is available')
    # A single authenticated, same-origin session; never export cookies or tokens.
    page = next((p for p in pages if p['url'].startswith('https://codeforces.com/mashups')), pages[0])
    ws = websocket.create_connection(page['webSocketDebuggerUrl'], timeout=90, suppress_origin=True)
    try:
        ws.send(json.dumps(dict(id=1, method='Runtime.evaluate', params=dict(expression=expression, returnByValue=True, awaitPromise=True))))
        while True:
            result = json.loads(ws.recv())
            if result.get('id') == 1:
                if result.get('error') or result.get('result', {}).get('exceptionDetails'):
                    raise RuntimeError('Browser operation failed; inspect state before retrying a write')
                return json.loads(result['result']['result']['value'])
    finally:
        ws.close()


def command(target_id, method, params):
    pages = requests.get('http://127.0.0.1:9222/json/list', timeout=10).json()
    page = next(p for p in pages if p.get('id') == target_id)
    ws = websocket.create_connection(page['webSocketDebuggerUrl'], timeout=90, suppress_origin=True)
    try:
        ws.send(json.dumps(dict(id=1, method=method, params=params)))
        while True:
            response = json.loads(ws.recv())
            if response.get('id') == 1:
                if response.get('error') or response.get('result', {}).get('exceptionDetails'):
                    raise RuntimeError(f'Browser command failed: {method}')
                return response.get('result', {})
    finally:
        ws.close()


def on_target(target_id, expression):
    result = command(target_id, 'Runtime.evaluate', dict(expression=expression, returnByValue=True, awaitPromise=True))
    return result.get('result', {}).get('value')


def work_target():
    pages = requests.get('http://127.0.0.1:9222/json/list', timeout=10).json()
    if WORK_TARGET.exists():
        saved = json.loads(WORK_TARGET.read_text(encoding='utf-8'))
        if any(p.get('id') == saved['id'] and p.get('url', '').startswith('https://codeforces.com/') for p in pages):
            return saved['id']
    page = next(p for p in pages if p.get('type') == 'page' and p.get('url', '').startswith('https://codeforces.com/'))
    created = command(page['id'], 'Target.createTarget', dict(url='https://codeforces.com/mashups', background=True))
    WORK_TARGET.write_text(json.dumps(dict(id=created['targetId'], created_by='contest_name_audit')), encoding='utf-8')
    return created['targetId']


def navigate(target, path):
    if not re.fullmatch(r'/gym/edit/\d+|/mashups', path):
        raise ValueError('Unexpected management route')
    command(target, 'Page.navigate', dict(url='https://codeforces.com' + path))
    for _ in range(60):
        try:
            state = on_target(target, "JSON.stringify({path:location.pathname,ready:document.readyState,account:!!document.querySelector('#header a[href=\"/profile/DeruckLoveNewTechnology\"]'),form:!!document.querySelector('[name=contestEditFormSubmitted]')})")
            state = json.loads(state) if state else {}
            if state.get('path') == path and state.get('ready') == 'complete' and state.get('account') and (path == '/mashups' or state.get('form')):
                # Let Codeforces populate local date/time and language controls.
                time.sleep(.8)
                return
        except (RuntimeError, KeyError, json.JSONDecodeError):
            pass
        time.sleep(.5)
    raise RuntimeError('Management page did not become ready')


SNAPSHOT = r'''(async()=>{
 const f=[...document.forms].find(f=>f.querySelector('[name=contestEditFormSubmitted]'));
 if(!f||!document.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Missing account/edit form');
 const fields=[...f.elements].filter(e=>e.name&&!/csrf|token|password|_tta/i.test(e.name)).map(e=>({
   name:e.name,type:e.type,value:e.type==='file'?'':e.value,checked:e.checked,
   selected:e.options?[...e.options].filter(o=>o.selected).map(o=>o.value):undefined
 }));
 const id=location.pathname.split('/').pop();
 const r=await fetch('/gym/'+id,{credentials:'same-origin'});
 if(!r.ok)throw Error('Dashboard unavailable');
 const d=new DOMParser().parseFromString(await r.text(),'text/html');d.querySelectorAll('script,style').forEach(e=>e.remove());
 const problems=[...d.querySelectorAll('table.problems tr')].filter(tr=>tr.querySelector('a[href^="/gym/'+id+'/problem/"]')).map(tr=>{
   const a=[...tr.querySelectorAll('a[href^="/gym/'+id+'/problem/"]')];
   return {index:a[0].textContent.trim(),name:a[a.length-1].textContent.trim(),
     editLink:tr.querySelector('a[href^="/gym/'+id+'/problems/edit/"]')?.getAttribute('href')||''};
 });
 return JSON.stringify({id,fields,problems,dashboardTitle:d.title});
})()'''


def snapshot(target):
    value = json.loads(on_target(target, SNAPSHOT))
    fields = {f['name']: f['value'] for f in value['fields']}
    for initial, day, clock in (('initialDatetime', 'startDay', 'startTime'), ('initialUnfreezeTime', 'unfreezeDay', 'unfreezeTime')):
        if fields.get(initial) and not (fields.get(day) and fields.get(clock)):
            raise RuntimeError('Date controls are not initialized; do not submit this form')
    return value


def configuration_changes(before, after):
    ignored = {'englishName', 'russianName', 'clientTimezoneOffset'}
    def config(value):
        return [{k: v for k, v in field.items() if k != 'type'} for field in value['fields'] if field['name'] not in ignored]
    differences = []
    if config(before) != config(after):
        differences.append('configuration')
    if before['problems'] != after['problems']:
        differences.append('problems')
    return differences


def write(name, value):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


READ_LISTS = r'''(async()=>{
 const load=async path=>{const r=await fetch(path,{credentials:'same-origin'});if(!r.ok)throw Error('HTTP '+r.status);
   const d=new DOMParser().parseFromString(await r.text(),'text/html');
   if(!d.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Unexpected account');
   d.querySelectorAll('script,style').forEach(e=>e.remove());return d;};
 const summarize=(d)=>[...d.querySelectorAll('tr[data-contestId]')].map(tr=>{
   const id=tr.getAttribute('data-contestId');
   const td=tr.querySelector('td').cloneNode(true);
   td.querySelectorAll('a,script,style,form,input,button,.notice').forEach(e=>e.remove());
   return {id,name:td.textContent.trim().replace(/\s+/g,' '),
     deleted:!!tr.closest('.deletedContests,.deletedContestsFrame')||!!tr.querySelector('.restoreContest'),
     owned:/Prepared by\s*DeruckLoveNewTechnology/.test(tr.textContent.replace(/\s+/g,' ')),
     editLink:tr.querySelector('a[href="/gym/edit/'+id+'"]')?.getAttribute('href')||'',
     text:tr.textContent.trim().replace(/\s+/g,' ')};
 });
 const [mashups,group]=await Promise.all([load('/mashups'),load('/group/cHYZzIqli0/contests')]);
 return JSON.stringify({owner:'DeruckLoveNewTechnology',mashups:summarize(mashups),group:summarize(group)});
})()'''


def inspect():
    data = evaluate(READ_LISTS)
    for row in data['mashups'] + data['group']:
        row['decoded_name'] = decode_name(row['name'])
        row['encoding_error'] = row['name'] != row['decoded_name']
    write('inventory.json', data)
    owned = [r for r in data['mashups'] if r['owned'] and not r['deleted']]
    print(json.dumps(dict(active_owned=owned, group=data['group'], deleted_skipped=sum(r['deleted'] for r in data['mashups'])), ensure_ascii=False, indent=2))


def prepare():
    inventory = json.loads((OUT / 'inventory.json').read_text(encoding='utf-8'))
    selected = []
    for row in inventory['mashups']:
        if not row['owned'] or row['deleted']:
            continue
        name = decode_name(row['name'])
        reason = 'HTML entity encoding' if row['encoding_error'] else ''
        if row['id'] in SPELLING_FIXES:
            old, replacement = SPELLING_FIXES[row['id']]
            if name == old:
                name, reason = replacement, 'Vietnamese spelling'
        if reason:
            selected.append(dict(id=row['id'], before=row['name'], after=name, reason=reason))
    target = work_target()
    for row in selected:
        navigate(target, '/gym/edit/' + row['id'])
        before = snapshot(target)
        actual = next(f['value'] for f in before['fields'] if f['name'] == 'englishName')
        if decode_name(actual) != decode_name(row['before']):
            raise RuntimeError('Contest name changed since inspection: ' + row['id'])
        write('before_' + row['id'] + '.json', before)
        print(json.dumps(dict(id=row['id'], name=row['before'], proposed=row['after'], problems=len(before['problems']),
                              dates={f['name']: f['value'] for f in before['fields'] if f['name'] in ('initialDatetime','startDay','startTime','duration','visibility')}), ensure_ascii=False), flush=True)
    plan = dict(owner=OWNER, checked=sum(r['owned'] and not r['deleted'] for r in inventory['mashups']),
                skipped_deleted=sum(r['deleted'] for r in inventory['mashups']), changes=selected)
    write('plan.json', plan)


def apply():
    plan = json.loads((OUT / 'plan.json').read_text(encoding='utf-8'))
    assert plan['owner'] == OWNER
    if (OUT / 'completed.json').exists():
        raise RuntimeError('This audit is complete; do not overwrite the audit history')
    target = work_target()
    completed = json.loads((OUT / 'progress.json').read_text(encoding='utf-8'))['completed'] if (OUT / 'progress.json').exists() else []
    for row in plan['changes']:
        identifier = row['id']
        if any(item['id'] == identifier for item in completed):
            continue
        assert re.fullmatch(r'\d+', identifier)
        navigate(target, '/gym/edit/' + identifier)
        current = snapshot(target)
        original = json.loads((OUT / ('before_' + identifier + '.json')).read_text(encoding='utf-8'))
        if configuration_changes(original, current):
            raise RuntimeError('Source settings changed since preparation: ' + identifier)
        current_name = next(f['value'] for f in current['fields'] if f['name'] == 'englishName')
        if decode_name(current_name) not in (decode_name(row['before']), row['after']):
            raise RuntimeError('Unexpected concurrent name edit: ' + identifier)
        names = {}
        for field in current['fields']:
            if field['name'] not in ('englishName', 'russianName'):
                continue
            value = decode_name(field['value'])
            if value == decode_name(row['before']) or field['name'] == 'englishName':
                value = row['after']
            names[field['name']] = value
        write('submitted_' + identifier + '.json', dict(id=identifier, names=names, source='current rendered edit form'))
        expression = r'''(async()=>{
          if(location.pathname!=='/gym/edit/CONTEST_ID'||!document.querySelector('#header a[href="/profile/DeruckLoveNewTechnology"]'))throw Error('Wrong contest/account');
          const names=NAME_VALUES;
          const f=[...document.forms].find(f=>f.querySelector('[name=contestEditFormSubmitted]'));
          const body=new URLSearchParams();for(const[k,v]of new FormData(f)){if(typeof v==='string')body.append(k,v);}
          for(const[k,v]of Object.entries(names))body.set(k,v);
          // Codeforces stores UTC offset with the opposite sign to Date.getTimezoneOffset().
          // Its rendered form already contains the initialized value.
          if(!body.get('clientTimezoneOffset'))throw Error('Timezone control is not initialized');
          const csrf=Codeforces.getCsrfToken();body.set('csrf_token',csrf);
          const response=await fetch(new URL(f.getAttribute('action')||location.href,location.href).href,
            {method:'POST',credentials:'same-origin',body,headers:{'X-Csrf-Token':csrf}});
          const d=new DOMParser().parseFromString(await response.text(),'text/html');d.querySelectorAll('script,style').forEach(e=>e.remove());
          return JSON.stringify({status:response.status,title:d.title,
            stillEditForm:!!d.querySelector('[name=contestEditFormSubmitted]'),
            errors:[...d.querySelectorAll('.error,[class*="error-for__"]')].map(e=>e.textContent.trim()).filter(Boolean)});
        })()'''.replace('CONTEST_ID', identifier).replace('NAME_VALUES', json.dumps(names, ensure_ascii=False))
        response = json.loads(on_target(target, expression))
        write('response_' + identifier + '.json', response)
        if response['status'] != 200 or response['errors'] or response['stillEditForm']:
            raise RuntimeError('Save was not confirmed: ' + identifier)
        navigate(target, '/gym/edit/' + identifier)
        after = snapshot(target)
        write('after_' + identifier + '.json', after)
        differences = configuration_changes(current, after)
        actual = next(f['value'] for f in after['fields'] if f['name'] == 'englishName')
        if differences or decode_name(actual) != row['after']:
            raise RuntimeError('Post-save verification differs: ' + identifier + ' ' + str(differences))
        completed.append(dict(row, problems=len(after['problems']), settings_unchanged=True))
        write('progress.json', dict(completed=completed))
        print(json.dumps(dict(id=identifier, name=row['after'], problems=len(after['problems']), verified=True), ensure_ascii=False), flush=True)
    final = evaluate(READ_LISTS)
    active = {r['id']: r for r in final['mashups'] if r['owned'] and not r['deleted']}
    for row in completed:
        if row['id'] not in active or active[row['id']]['name'] != row['after']:
            raise RuntimeError('Final list title differs: ' + row['id'])
    intended = {row['id']: row['after'] for row in completed}
    for row in final['group']:
        if not row['deleted'] and row['id'] in intended and row['name'] != intended[row['id']]:
            raise RuntimeError('Group list title differs: ' + row['id'])
    remaining = [r['id'] for r in active.values() if decode_name(r['name']) != r['name']]
    if remaining:
        raise RuntimeError('Encoding errors remain in active contests: ' + ', '.join(remaining))
    write('final_inventory.json', final)
    write('completed.json', dict(checked=plan['checked'], corrected=len(completed), changes=completed,
                                 remaining_encoding_errors=remaining, skipped_deleted=plan['skipped_deleted']))
    command(target, 'Target.closeTarget', dict(targetId=target))
    print(json.dumps(dict(checked=plan['checked'], corrected=len(completed), remaining_encoding_errors=remaining), ensure_ascii=False), flush=True)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['inspect', 'prepare', 'apply'])
    args = parser.parse_args()
    if args.action == 'inspect':
        inspect()
    elif args.action == 'prepare':
        prepare()
    else:
        apply()
