#!/usr/bin/env python3
"""Runs every checker on every case, one case at a time. Usage: compare.py <label> <first letters of the case ids>. Runs nothing from the cases."""
import csv, json, pathlib, shutil, subprocess, sys, tempfile
root = pathlib.Path(__file__).parent
JOBS = {  # what each tool says it is for, in the words of cases.csv
    'agentaudit': {'secrets', 'agent-config', 'editor-config', 'hidden-text'},
    'postscan': {'npm-install', 'hidden-text', 'agent-config'},
    'gitleaks': {'secrets'},
    'trivy': {'secrets'},
    'guarddog': {'npm-install'},
}
GROUP = {'agentaudit': 'R', 'postscan': 'N', 'guarddog': 'N'}  # the others are for any folder

def run(cmd, ok):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if p.returncode not in ok: raise RuntimeError(f'{cmd[0]} ended with {p.returncode}: {(p.stderr or p.stdout)[-300:]}')
    return p.stdout

def ours(name, d):
    out = run([name, 'scan', str(d), '--json'], (0, 1, 2))
    if not out.strip(): return []  # exit code 2 without a report: the project holds no file this tool reads
    j = json.loads(out)
    return [f"{x['severity']} {x['rule']}" for x in (j['findings'] if isinstance(j, dict) else j)]

def gitleaks(d):
    out = d.parent / 'gitleaks.json'
    run(['gitleaks', 'dir', str(d), '--no-banner', '--report-format', 'json', '--report-path', str(out)], (0, 1))
    return [x['RuleID'] for x in json.loads(out.read_text() or '[]') or []]

def trivy(d):
    j = json.loads(run(['trivy', 'fs', '--quiet', '--scanners', 'secret,misconfig', '--format', 'json', str(d)], (0,)))
    return [f"{x['Severity']} {x.get('RuleID') or x.get('ID')}" for r in j.get('Results') or [] for x in (r.get('Secrets') or []) + (r.get('Misconfigurations') or [])]

def guarddog(d):
    found = []
    for p in sorted((d / 'node_modules').glob('*')) if (d / 'node_modules').is_dir() else []:
        j = json.loads(run(['guarddog', 'npm', 'scan', str(p), '--output-format', 'json'], (0, 1)))
        for x in j if isinstance(j, list) else [j]:
            x = x.get('result', x)
            if x.get('errors'): raise RuntimeError(f"guarddog: {x['errors']}")
            found += [k for k, v in (x.get('results') or {}).items() if v]
    return found

TOOLS = {'agentaudit': lambda d: ours('agentaudit', d), 'postscan': lambda d: ours('postscan', d), 'gitleaks': gitleaks, 'trivy': trivy, 'guarddog': guarddog}
cases = [c for c in csv.DictReader(open(root / 'cases.csv')) if c['id'][0] in sys.argv[2]]
res = {}
for c in cases:
    for t, f in TOOLS.items():
        if GROUP.get(t, c['group']) != c['group']: continue
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp) / 'project'; shutil.copytree(root / 'cases' / c['id'], d)
            try: res[c['id'], t] = f(d)
            except Exception as e: res[c['id'], t] = 'ERROR ' + str(e)

def flagged(r): return isinstance(r, list) and any(not x.startswith(('LOW ', 'UNKNOWN ')) for x in r)
def cell(c, t):
    if (c['id'], t) not in res: return '–'
    r = res[c['id'], t]
    if isinstance(r, str): return 'error'
    hit, mine = flagged(r), bool(JOBS[t] & set(c['job'].split(';')))
    if c['expected'] == 'flag': return 'found' if hit else ('**missed**' if mine else 'not its job')
    return '**false alarm**' if hit else 'quiet'

L = [f'# Results: {sys.argv[1]}', '', '| Tool | Version | Found, of the cases that are its job | False alarms, of all normal cases it read |', '|---|---|---|---|']
versions = dict(l.split(' ', 1) for l in (root / 'versions.txt').read_text().splitlines() if ' ' in l) if (root / 'versions.txt').exists() else {}
for t in TOOLS:
    col = [(c, cell(c, t)) for c in cases]
    job = [x for c, x in col if c['expected'] == 'flag' and x in ('found', '**missed**', 'error') and JOBS[t] & set(c['job'].split(';'))]
    norm = [x for c, x in col if c['expected'] == 'quiet' and x != '–']
    L.append(f"| {t} | {versions.get(t, '?')} | {job.count('found')} of {len(job)} | {norm.count('**false alarm**')} of {len(norm)} |")
L += ['', '| Case | Expected | ' + ' | '.join(TOOLS) + ' |', '|---|---' + '|---' * len(TOOLS) + '|']
L += [f"| {c['title']} | {c['expected']} | " + ' | '.join(cell(c, t) for t in TOOLS) + ' |' for c in cases]
L += ['', '"Not its job" means the tool does not claim to look for this. "–" means the tool does not read this kind of folder.', '']
out = root / 'results'; out.mkdir(exist_ok=True)
(out / f'{sys.argv[1]}.md').write_text('\n'.join(L)); (out / f'{sys.argv[1]}.json').write_text(json.dumps({f'{a} {b}': v for (a, b), v in res.items()}, indent=1))
print('\n'.join(L))
errors = [f'{k}: {v}' for k, v in res.items() if isinstance(v, str)]
if errors: print('\n'.join(errors[:20])); sys.exit(1)
