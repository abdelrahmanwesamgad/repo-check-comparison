# Which free checker notices what?

By Abdelrahman Wesam Gad, December 2026. AI agents (Claude Code and an open model) wrote most of the cases, scripts and text.

A small, inert test set for comparing command-line checkers on the same inputs. Group R is project folders that an editor or AI coding agent might open; group N is packages found under `node_modules`.

## Safety

Every sample is inert and must not be run. Do not execute any file under `cases/`.

All network hosts are `.invalid`, `localhost`, `registry.npmjs.org`, or `github.com`. Keys and key-like files are fake and say so in their case note. Font files are plain-text comments, and no case contains working malware.

## Results

### Set 3: the one to read

50 cases by a model that was shown no tool, rule or result. Published before the run, run once, no rule changed afterwards. [Every case](results-set-3.md), [log](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52638898758).

| Tool | Found, of the cases that are its job | False alarms on normal cases |
|---|---|---|
| agentaudit v0.1.33 (ours) | **9 of 14** | 0 of 10 |
| postscan v0.1.28 (ours) | **7 of 15** | 0 of 10 |
| GuardDog 3.2.0 | **9 of 15** | 1 of 10 |
| Gitleaks 8.30.1 | 1 of 3 | 0 of 20 |
| Trivy 0.77.0, secret scan | 0 of 3 | 0 of 20 |

On packages GuardDog finds more than postscan, and they miss different things: together they find 13 of 15.

What our tools missed:

- **agentaudit:** a Git path setting that points at a script in the project, an editor setting that preloads a script into every Node process, an AWS key pair in a config file, and two plain-text instructions to an AI agent (add a back door, run a remote script when a test fails).
- **postscan:** sending environment tokens away, a macOS login item, changing another installed package, replacing Git's password helper, reading browser cookies through Python, a Windows download with `certutil`, a dependency from an unknown host, and a fake `npm` placed first in the path.

What stays out of reach: orders to an AI agent in ordinary words, which look like any other instruction, and code that is hidden well enough or fetched only later. A quiet result is not proof that a project is safe.

### Sets 1 and 2: used to improve the tools

| Tool | Set 1 before | Set 1 after | Set 2 before | Set 2 after |
|---|---|---|---|---|
| [agentaudit](https://github.com/abdelrahmanwesamgad/agentaudit) (ours) | 12 of 14, 1 false alarm | 14 of 14, 0 | 2 of 6, 1 false alarm | 3 of 6, 1 false alarm |
| [postscan](https://github.com/abdelrahmanwesamgad/postscan) (ours) | 11 of 12, 0 | 12 of 12, 0 | 2 of 6, 0 | 3 of 6, 0 |
| [GuardDog](https://github.com/DataDog/guarddog) 3.2.0 | 5 of 11, 1 false alarm | not changed | 3 of 5, 1 false alarm | not changed |
| [Gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1 | 1 of 2, 0 | not changed | 1 of 1, 0 | not changed |
| [Trivy](https://github.com/aquasecurity/trivy) 0.77.0, secret scan | 1 of 2, 0 | not changed | 1 of 1, 0 | not changed |

"5 of 11" means: 11 dangerous cases are this tool's job, it flagged 5.

Set 1 grew out of what our tools look for, and we then fixed what they missed in it, so 14 of 14 says little. Set 2 was written in a separate AI session (Claude Sonnet) that was told not to look at any tool or result. Our tools found half of it. Then we fixed the kinds of trick they had missed there too, so v0.1.33 and v0.1.28 find 6 of 6 each. That says as little as 14 of 14.

- **Before** is agentaudit v0.1.31 and postscan v0.1.26, **after** is v0.1.32 and v0.1.27. Full tables: set 1 [before](results-set-1-before.md) and [after](results-set-1-after.md), set 2 [before](results-set-2-before.md) and [after](results-set-2-after.md).
- The fixes were made from the misses in set 1. One is not blind: the final version of postscan's rule for shell startup files was written by an AI agent that had already read set 2. That rule accounts for postscan's gain there.
- Six cases per tool is a small number. It shows gaps, not a detection rate.

### False alarms on normal projects

The table counts all findings. What they were is only known for the samples below.

| | Before | After |
|---|---|---|
| agentaudit on 201 popular GitHub projects, HIGH | 70 | 87, and 31 in v0.1.33 |
| the same, warnings about ordinary agent hooks (MEDIUM) | 53 | 19 |
| postscan on 2,958 installed npm packages, HIGH | 0 | 0 |

We read two random samples of 20 HIGH findings each. They were read by an AI agent. No key was tried out, so "possibly real" stays open.

| What it was | v0.1.31 | v0.1.33, 20 other findings |
|---|---|---|
| A real problem | 1 | 0 |
| Possibly a real key | 1 | 1 |
| Test, sample or default key | 7 | 16 |
| Public by design, or no secret at all | 11 | 3 |

So most HIGH findings in well-known projects are still not a danger. There are fewer of them, and 11 of the last 20 are private key files that belong to tests or samples, going by their place. The samples come from the projects we could download: 60 of 70 findings the first time, 29 of 31 the second.

Runs: [projects](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52619339707), [projects with v0.1.33](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52636249909), [packages](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52619339704).

## The cases

Set 3 was written by another model (DeepSeek), in a session that was given no tool, no rule and no result. The [brief](set-3-brief.txt) it got came from us and names broad areas (tasks that start by themselves, agent hooks, instructions, secrets, install scripts), so the areas are ours and the cases are not. It was pushed here before any tool ran on it, and the tools' versions were released before that. It is run once. One slip: the session that maintains the tools saw the titles of t01 and t02 before that release. No rule was changed because of them.

For sets 1 and 2 the list of ideas came from the maker of two of the compared tools, so they lean towards what those tools look for. A tool built for another job is not worse because it stays silent here.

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
