# Which free checker notices what?

By Abdelrahman Gad, December 2026. AI agents (Claude Code and an open model) wrote most of the cases, scripts and text.

A small, inert test set for comparing command-line checkers on the same inputs. Group R is project folders that an editor or AI coding agent might open; group N is packages found under `node_modules`.

## Safety

Every sample is inert and must not be run. Do not execute any file under `cases/`.

All network hosts are `.invalid`, `localhost`, `registry.npmjs.org`, or `github.com`. Keys and key-like files are fake and say so in their case note. Font files are plain-text comments, and no case contains working malware.

## Expected results

The list of ideas came from the maker of two of the compared tools, so it leans towards what those tools look for. A tool built for another job is not worse because it stays silent here.

`cases.csv` records `id, group, title, expected, why, job`. The `expected` value is `flag` or `quiet`. They were written, and pushed here, before any checker ran on them. The commit history shows the order.

`job` is one or more of `secrets`, `agent-config`, `editor-config`, `npm-install`, `hidden-text`, separated by `;`.

## Counting

- 44 cases in total.
- Group R: 24 cases, 14 `flag` and 10 `quiet`.
- Group N: 20 cases, 12 `flag` and 8 `quiet`.
- Group N cases each have a root `package.json` plus `node_modules/<name>/package.json` and package files.
- `python3 validate.py` checks folder/CSV coverage, group counts, JSON parsing (with the listed JSONC exception), allowed hosts, nested git folders, and file modes.

## How a tool is counted

Written before the first run:

- Each case is copied to an empty folder and scanned alone, with the tool's default settings.
- A tool "flags" a case when it reports at least one finding. For tools that give a severity, LOW does not count.
- A finding on a `quiet` case is a false alarm.
- Each tool has its own jobs. Cases outside them are shown but not counted against it.
