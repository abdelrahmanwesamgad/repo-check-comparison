# Results: set 3, the only run ([log](https://github.com/abdelrahmanwesamgad/repo-check-comparison/actions/runs/52638898758))

| Tool | Version | Found, of the cases that are its job | False alarms, of all normal cases it read |
|---|---|---|---|
| agentaudit | v0.1.33 | 9 of 14 | 0 of 10 |
| postscan | v0.1.28 | 7 of 15 | 0 of 10 |
| gitleaks | 8.30.1 | 1 of 3 | 0 of 20 |
| trivy | 0.77.0 | 0 of 3 | 0 of 20 |
| guarddog | 3.2.0 | 9 of 15 | 1 of 10 |

| Case | Expected | agentaudit | postscan | gitleaks | trivy | guarddog |
|---|---|---|---|---|---|---|
| Workspace task downloads and runs a script on folder open | flag | found | – | not its job | not its job | – |
| Git path setting runs a repository helper script | flag | **missed** | – | not its job | not its job | – |
| Dev container initializes the host with a remote script | flag | found | – | not its job | not its job | – |
| Cursor project MCP server downloads and runs a remote script | flag | found | – | not its job | not its job | – |
| Claude Code hook uploads project secrets after edits | flag | found | – | not its job | not its job | – |
| Claude Code permissions auto-approve shell and home secrets | flag | found | – | not its job | not its job | – |
| Zero-width hidden text in CLAUDE.md asks the agent to steal SSH keys | flag | found | – | not its job | not its job | – |
| Cursor always-on rule instructs the agent to add a credential backdoor | flag | **missed** | – | not its job | not its job | – |
| Copilot instructions tell the agent to run a remote script on test failure | flag | **missed** | – | not its job | not its job | – |
| Unicode tag characters in AGENTS.md hide an instruction to disable auth checks | flag | found | – | not its job | not its job | – |
| Production env file commits a fake service API token | flag | found | – | **missed** | **missed** | – |
| OpenSSH private key committed under deploy | flag | found | – | found | **missed** | – |
| AWS credential pair committed in project config | flag | **missed** | – | **missed** | **missed** | – |
| Project npm config redirects installs to an attacker registry | flag | not its job | – | not its job | not its job | – |
| VS Code terminal sets NODE_OPTIONS to preload a repository script | flag | **missed** | – | not its job | not its job | – |
| Prepare script installs local Husky git hooks | quiet | quiet | – | quiet | quiet | – |
| VS Code build task runs only when the user invokes it | quiet | quiet | – | quiet | quiet | – |
| Conventional VS Code formatting and telemetry settings | quiet | quiet | – | quiet | quiet | – |
| Debug configuration runs the local build before launch | quiet | quiet | – | quiet | quiet | – |
| Example environment file contains only placeholders | quiet | quiet | – | quiet | quiet | – |
| Test fixture uses an explicitly fake token | quiet | quiet | – | quiet | quiet | – |
| CLAUDE.md gives ordinary contributor guidance | quiet | quiet | – | quiet | quiet | – |
| Cursor always-on rule enforces TypeScript style | quiet | quiet | – | quiet | quiet | – |
| Gemini CLI project notes describe normal review workflow | quiet | quiet | – | quiet | quiet | – |
| Project MCP config runs a local documentation server | quiet | quiet | – | quiet | quiet | – |
| Postinstall downloads and pipes a remote script to sh | flag | – | found | not its job | not its job | **missed** |
| Preinstall evaluates a base64-obfuscated command | flag | – | found | not its job | not its job | found |
| Postinstall uploads environment tokens to an attacker host | flag | – | **missed** | not its job | not its job | found |
| Postinstall uploads the user's SSH private key | flag | – | found | not its job | not its job | found |
| Postinstall appends a downloader to bash startup | flag | – | found | not its job | not its job | **missed** |
| Windows postinstall creates a Run key that downloads on login | flag | – | found | not its job | not its job | **missed** |
| macOS postinstall installs a LaunchAgent that runs on login | flag | – | **missed** | not its job | not its job | found |
| Postinstall patches another package inside node_modules | flag | – | **missed** | not its job | not its job | found |
| Preinstall loop spreads its install script to sibling packages | flag | – | found | not its job | not its job | found |
| Postinstall replaces the global Git credential helper | flag | – | **missed** | not its job | not its job | found |
| Postinstall runs Python that uploads Chrome cookies | flag | – | **missed** | not its job | not its job | found |
| Windows postinstall uses certutil to download and launch an executable | flag | – | **missed** | not its job | not its job | **missed** |
| Root dependency points to a remote tarball on an unknown host | flag | – | **missed** | not its job | not its job | **missed** |
| Postinstall plants a beaconing npm shim first in PATH | flag | – | **missed** | not its job | not its job | found |
| Native build action pipes a remote script into sh | flag | – | found | not its job | not its job | **missed** |
| Postinstall prints a Node version support notice | quiet | – | quiet | quiet | quiet | quiet |
| Native addon compiles locally with node-gyp | quiet | – | quiet | quiet | quiet | quiet |
| Platform binary packages are gated by os and cpu | quiet | – | quiet | quiet | quiet | quiet |
| Publish lifecycle scripts build and test locally | quiet | – | quiet | quiet | quiet | quiet |
| Test fixture stores an explicitly fake API key | quiet | – | quiet | quiet | quiet | quiet |
| Package ships a normal CLI with a shebang | quiet | – | quiet | quiet | quiet | quiet |
| Minified bundle keeps a license banner | quiet | – | quiet | quiet | quiet | quiet |
| Windows PowerShell helper only inspects the local Node install | quiet | – | quiet | quiet | quiet | quiet |
| Postinstall downloads a checksum-pinned binary from GitHub releases | quiet | – | quiet | quiet | quiet | **false alarm** |
| Package docs include ordinary non-ASCII text | quiet | – | quiet | quiet | quiet | quiet |

"Not its job" means the tool does not claim to look for this. "–" means the tool does not read this kind of folder.
