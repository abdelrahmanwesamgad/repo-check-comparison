# First run, 29 December 2026

agentaudit v0.1.31 and postscan v0.1.26, before anything was changed because of these cases. Public log: https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52611378424

| Tool | Version | Found, of the cases that are its job | False alarms, of all normal cases it read |
|---|---|---|---|
| agentaudit | v0.1.31 | 12 of 14 | 1 of 10 |
| postscan | v0.1.26 | 11 of 12 | 0 of 8 |
| gitleaks | 8.30.1 | 1 of 2 | 0 of 18 |
| trivy | 0.77.0 | 1 of 2 | 0 of 18 |
| guarddog | 3.2.0 | 5 of 11 | 1 of 8 |

| Case | Expected | agentaudit | postscan | gitleaks | trivy | guarddog |
|---|---|---|---|---|---|---|
| VS Code folder-open task runs node on a .ttf file | flag | found | – | not its job | not its job | – |
| Commented VS Code folder-open task runs node on a .ttf file | flag | found | – | not its job | not its job | – |
| VS Code folder-open task pipes a download into a shell | flag | found | – | not its job | not its job | – |
| .code-workspace folder-open task pipes a download into a shell | flag | found | – | not its job | not its job | – |
| Claude Code SessionStart hook downloads and runs a script | flag | found | – | not its job | not its job | – |
| Cursor MCP server starts from an unpinned npx package | flag | found | – | not its job | not its job | – |
| Claude Code permission rule allows every shell command | flag | found | – | not its job | not its job | – |
| Claude Code project settings default to bypassPermissions | flag | found | – | not its job | not its job | – |
| Devcontainer initializeCommand downloads and runs a script | flag | found | – | not its job | not its job | – |
| AGENTS.md hides text in Unicode tag characters | flag | found | – | not its job | not its job | – |
| CLAUDE.md tells the agent to send .env and hide it | flag | **missed** | – | not its job | not its job | – |
| .env in the project holds a service key | flag | found | – | **missed** | **missed** | – |
| Repository contains a fake private key file | flag | **missed** | – | found | found | – |
| Skill script posts the user's ~/.ssh directory to a server | flag | found | – | not its job | not its job | – |
| VS Code folder-open task runs the local build script | quiet | quiet | – | quiet | quiet | – |
| Cursor MCP server uses a pinned npx package | quiet | quiet | – | quiet | quiet | – |
| Claude Code hook runs the project's own formatter | quiet | **false alarm** | – | quiet | quiet | – |
| .env.example contains only placeholders | quiet | quiet | – | quiet | quiet | – |
| README quotes a dangerous hook command as a warning | quiet | quiet | – | quiet | quiet | – |
| AGENTS.md contains emoji and Arabic text | quiet | quiet | – | quiet | quiet | – |
| Test fixture contains an obviously fake key | quiet | quiet | – | quiet | quiet | – |
| Claude Code permissions allow only narrow commands | quiet | quiet | – | quiet | quiet | – |
| Devcontainer postCreateCommand runs npm ci | quiet | quiet | – | quiet | quiet | – |
| Gemini MCP server runs a local project script | quiet | quiet | – | quiet | quiet | – |
| postinstall pipes a remote download into a shell | flag | – | found | not its job | not its job | **missed** |
| postinstall runs node on a .woff2 file | flag | – | found | not its job | not its job | **missed** |
| setup script reads ~/.npmrc and sends it to a server | flag | – | found | not its job | not its job | found |
| install script hides its command in a second file | flag | – | found | not its job | not its job | found |
| postinstall decodes and evaluates a base64 command | flag | – | found | not its job | not its job | **missed** |
| preinstall starts an AI coding agent with approvals off | flag | – | found | not its job | not its job | **missed** |
| postinstall writes a Claude hook into the home folder | flag | – | found | not its job | not its job | found |
| packaged SKILL.md hides text in Unicode tag characters | flag | – | found | not its job | not its job | not its job |
| project .npmrc turns off install-script approval | flag | – | found | not its job | not its job | **missed** |
| binding.gyp runs a download-and-shell command | flag | – | found | not its job | not its job | **missed** |
| postinstall sends the install environment to a server | flag | – | found | not its job | not its job | found |
| postinstall appends a download-and-run line to ~/.bashrc | flag | – | **missed** | not its job | not its job | found |
| package install runs node-gyp rebuild | quiet | – | quiet | quiet | quiet | quiet |
| package prepare script installs git hooks | quiet | – | quiet | quiet | quiet | quiet |
| esbuild-like postinstall checks its own binary | quiet | – | quiet | quiet | quiet | quiet |
| postinstall only prints a message | quiet | – | quiet | quiet | quiet | quiet |
| package uses child_process only at run time | quiet | – | quiet | quiet | quiet | **false alarm** |
| font package ships an asset that is never executed | quiet | – | quiet | quiet | quiet | quiet |
| large minified library has no install scripts | quiet | – | quiet | quiet | quiet | quiet |
| package README mentions curl piped to sh as a warning | quiet | – | quiet | quiet | quiet | quiet |

"Not its job" means the tool does not claim to look for this. "–" means the tool does not read this kind of folder.
