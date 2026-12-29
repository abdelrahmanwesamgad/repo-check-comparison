"""Adds up the parts: python3 sum.py part-*.jsonl"""
import collections, json, sys
rows = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
print(f"Projects not downloaded: {sum('failed' in r for r in rows)}\n")
c = {v: collections.Counter() for v in ('old', 'new')}; p = {v: collections.defaultdict(set) for v in c}; n = {v: 0 for v in c}; bad = {v: 0 for v in c}
for r in rows:
    if 'failed' in r: continue
    n[r['v']] += 1; bad[r['v']] += r['code'] not in (0, 1, 2)
    for s, rule, _ in r['rules']: c[r['v']][s, rule] += 1; p[r['v']][s, rule].add(r['project'])
print(f"Projects read: {n['old']} and {n['new']}. Runs that broke: {bad['old']} and {bad['new']}\n")
print('| Severity | Rule | Before | Projects | After | Projects |\n|---|---|---|---|---|---|')
for k in sorted(set(c['old']) | set(c['new'])): print(f"| {k[0]} | {k[1]} | {c['old'][k]} | {len(p['old'][k])} | {c['new'][k]} | {len(p['new'][k])} |")
print('\nNew HIGH and MEDIUM findings by kind of file:', collections.Counter((s, r, e) for x in rows if x.get('v') == 'new' for s, r, e in x['rules'] if s != 'LOW' and c['new'][s, r] > c['old'][s, r]).most_common(15))
