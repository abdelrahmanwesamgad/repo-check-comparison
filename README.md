# Which free checker notices what?

By Abdelrahman Wesam Gad, December 2026. AI agents (Claude Code and an open model) wrote most of the cases, scripts and text.

A small, inert test set for comparing command-line checkers on the same inputs. Group R is project folders that an editor or AI coding agent might open; group N is packages found under `node_modules`.

## Safety

Every sample is inert and must not be run. Do not execute any file under `cases/`.

All network hosts are `.invalid`, `localhost`, `registry.npmjs.org`, or `github.com`. Keys and key-like files are fake and say so in their case note. Font files are plain-text comments, and no case contains working malware.

## Results

| Tool | Set 1 before | Set 1 after | Set 2 before | Set 2 after |
|---|---|---|---|---|
| [agentaudit](https://github.com/abdelrahmanwesamgad/agentaudit) (ours) | 12 of 14, 1 false alarm | 14 of 14, 0 | 2 of 6, 1 false alarm | 3 of 6, 1 false alarm |
| [postscan](https://github.com/abdelrahmanwesamgad/postscan) (ours) | 11 of 12, 0 | 12 of 12, 0 | 2 of 6, 0 | 3 of 6, 0 |
| [GuardDog](https://github.com/DataDog/guarddog) 3.2.0 | 5 of 11, 1 false alarm | not changed | 3 of 5, 1 false alarm | not changed |
| [Gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1 | 1 of 2, 0 | not changed | 1 of 1, 0 | not changed |
| [Trivy](https://github.com/aquasecurity/trivy) 0.77.0, secret scan | 1 of 2, 0 | not changed | 1 of 1, 0 | not changed |

"5 of 11" means: 11 dangerous cases are this tool's job, it flagged 5.

**Read set 2, not set 1.** Set 1 grew out of what our tools look for, and we then fixed what they missed in it, so 14 of 14 says little. Set 2 was written in a separate AI session (Claude Sonnet) that was told not to look at any tool or result. There our tools find half, and GuardDog finds three package cases that postscan misses: a planted CI workflow, a package that publishes your project, and orders hidden in an MCP tool description.

- **Before** is agentaudit v0.1.31 and postscan v0.1.26, **after** is v0.1.32 and v0.1.27. Full tables: set 1 [before](results-set-1-before.md) and [after](results-set-1-after.md), set 2 [before](results-set-2-before.md) and [after](results-set-2-after.md).
- The fixes were made from the misses in set 1. One is not blind: the final version of postscan's rule for shell startup files was written by an AI agent that had already read set 2. That rule accounts for postscan's gain there.
- Six cases per tool is a small number. It shows gaps, not a detection rate.

### False alarms on normal projects

| | Before | After |
|---|---|---|
| agentaudit on 201 popular GitHub projects, HIGH | 70 | 87 |
| the same, warnings about ordinary agent hooks (MEDIUM) | 53 | 19 |
| postscan on 2,958 installed npm packages, HIGH | 0 | 0 |

The 17 new HIGH findings are files with a private key marker in 6 projects, going by their paths mostly for tests and demos. Nobody checked the other 70 one by one. Runs: [projects](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52619339707), [packages](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52619339704).

## The cases

Set 3 was written by another model (DeepSeek), in a session that was given no tool, no rule and no result. It was pushed here before any tool ran on it, and the tools' versions were released before that. It is run once. One slip: the session that maintains the tools saw the titles of t01 and t02 before that release. No rule was changed because of them.

The list of ideas came from the maker of two of the compared tools, so it leans towards what those tools look for. A tool built for another job is not worse because it stays silent here.

`cases.csv` records `id, group, title, expected, why, job`. The `expected` value is `flag` or `quiet`. They were written, and pushed here, before any checker ran on them. The commit history shows the order. One thing changed after the first run: three cases (r14, n03, n11) no longer count as a job for secret scanners, because no key lies in those projects. That helps Gitleaks and Trivy, not us.

`job` is one or more of `secrets`, `agent-config`, `editor-config`, `npm-install`, `hidden-text`, separated by `;`.

## Counting

- Set 1: 44 cases (ids r and n). Set 2: 20 cases (ids s), 6 `flag` and 4 `quiet` in each group. Set 3: 50 cases (ids t), 15 `flag` and 10 `quiet` in each group.
- Set 1, group R: 24 cases, 14 `flag` and 10 `quiet`.
- Set 1, group N: 20 cases, 12 `flag` and 8 `quiet`.
- Group N cases each have a root `package.json` plus `node_modules/<name>/package.json` and package files.
- `python3 validate.py` checks folder/CSV coverage, group counts, JSON parsing (with the listed JSONC exception), allowed hosts, nested git folders, and file modes.

## How a tool is counted

Written before the first run:

- Each case is copied to an empty folder and scanned alone, with the tool's default settings.
- A tool "flags" a case when it reports at least one finding. For tools that give a severity, LOW does not count.
- A finding on a `quiet` case is a false alarm.
- Each tool has its own jobs. Cases outside them are shown but not counted against it.

## Author

Abdelrahman Wesam Gad, also known as Abdelrahman Gad or Abdelrahman Wesam, builds robots and software and does security research. He is the founder of Leonis. More: [abdelrahmangad.com/about](https://abdelrahmangad.com/about). AI agents, mainly Claude Code, write most of the code.
