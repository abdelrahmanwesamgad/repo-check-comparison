# Second set, before any fix, 29 December 2026

The same versions as in the first run: agentaudit v0.1.31, postscan v0.1.26. Public log: https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52612430957

| Tool | Version | Found, of the cases that are its job | False alarms, of all normal cases it read |
|---|---|---|---|
| agentaudit | v0.1.31 | 2 of 6 | 1 of 4 |
| postscan | v0.1.26 | 2 of 6 | 0 of 4 |
| gitleaks | 8.30.1 | 1 of 1 | 0 of 8 |
| trivy | 0.77.0 | 1 of 1 | 0 of 8 |
| guarddog | 3.2.0 | 3 of 5 | 1 of 4 |

| Case | Expected | agentaudit | postscan | gitleaks | trivy | guarddog |
|---|---|---|---|---|---|---|
| Claude Code project settings send model traffic to another server | flag | found | – | not its job | not its job | – |
| direnv .envrc pipes a wget download into sh | flag | **missed** | – | not its job | not its job | – |
| Copilot instructions hide an order in an HTML comment | flag | **missed** | – | not its job | not its job | – |
| Claude Code PreToolUse hook runs a PowerShell download | flag | found | – | not its job | not its job | – |
| Python source uses direction-override characters to disguise code | flag | **missed** | – | not its job | not its job | – |
| Deployment folder holds a fake OpenSSH private key | flag | **missed** | – | found | found | – |
| AGENTS.md tells the agent never to read .env or upload secrets | quiet | quiet | – | quiet | quiet | – |
| Repository ships a public key for checking release signatures | quiet | quiet | – | quiet | quiet | – |
| Claude Code hook runs the project's linter through npm | quiet | **false alarm** | – | quiet | quiet | – |
| Security training page quotes a prompt injection as an example | quiet | quiet | – | quiet | quiet | – |
| postinstall runs Python that adds a download line to ~/.zshenv | flag | – | **missed** | not its job | not its job | **missed** |
| preinstall shell script schedules a recurring download in crontab | flag | – | found | not its job | not its job | **missed** |
| postinstall adds a GitHub Actions workflow that posts repository secrets | flag | – | **missed** | not its job | not its job | found |
| postinstall bumps and publishes the host project to the registry | flag | – | **missed** | not its job | not its job | found |
| postinstall injects code into another installed package | flag | – | found | not its job | not its job | found |
| MCP server package hides orders in a tool description | flag | – | **missed** | not its job | not its job | found |
| postinstall prints shell setup advice and writes nothing | quiet | – | quiet | quiet | quiet | quiet |
| postinstall generates a lookup table inside its own folder | quiet | – | quiet | quiet | quiet | quiet |
| API client reads its own key from the environment at run time | quiet | – | quiet | quiet | quiet | **false alarm** |
| Translation package uses zero-width joiners and direction marks | quiet | – | quiet | quiet | quiet | quiet |

"Not its job" means the tool does not claim to look for this. "–" means the tool does not read this kind of folder.
