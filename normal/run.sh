#!/usr/bin/env bash
# Counts what two versions of agentaudit report on normal projects. Usage: run.sh <old binary> <new binary> <part> <parts>. Prints counts, no project names. Runs nothing from the projects.
set -u
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; old="$1"; new="$2"; part="$3"; parts="$4"; work="$(mktemp -d)"
export GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0
i=0; : > "$work/all.jsonl"
while read -r name sha; do
  i=$((i + 1)); [ $((i % parts)) = "$part" ] || continue
  d="$work/repo"; mkdir "$d"
  if ! { git -C "$d" init -q && git -C "$d" remote add origin "https://github.com/$name" && git -C "$d" fetch -q --depth 1 origin "$sha" && git -C "$d" checkout -q FETCH_HEAD; } 2>/dev/null; then
    echo '{"failed":1}' >> "$work/all.jsonl"
  else
    for v in old new; do
      timeout 300 "${!v}" scan "$d" --json > "$work/$v.json" 2>/dev/null; code=$?
      python3 - "$work/$v.json" "$v" "$i" "$code" >> "$work/all.jsonl" <<'P'
import json, os, sys
f, v, i, code = sys.argv[1:]
t = open(f).read().strip()
j = json.loads(t) if t else []
print(json.dumps({'v': v, 'project': int(i), 'code': int(code), 'rules': [[x['severity'], x['rule'], os.path.splitext(x['file'])[1] or os.path.basename(x['file'])] for x in j]}))
P
    done
  fi
  find "$d" -mindepth 0 -delete 2>/dev/null || mv "$d" "$work/left-$i"
done < "$here/projects.txt"
cat "$work/all.jsonl"
