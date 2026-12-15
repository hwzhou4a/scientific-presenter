# Using Scientific Presenter across agents

## Choose one setup

- **Chat only** — Paste the [standalone prompt](scientific-presenter/references/portable.txt) into the conversation or a project’s custom instructions. Attach only material you are allowed to share. The prompt contains the core editorial and figure rules. Detailed references and scripts come with the full package.
- **Native skill support** — Use the [Agent Skills](https://agentskills.io/specification) folder from the [ZIP](scientific-presenter.zip). Keep the references and scripts beside `SKILL.md`. Check that the path ends in `scientific-presenter/SKILL.md` with one copy of the folder name. See the host guides for [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://developers.openai.com/codex/skills/), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) and [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).
- **Project instructions** — If the agent can read files, place the extracted folder at the project root. Append the following to the instruction file your host reads, such as `AGENTS.md`, `CLAUDE.md` or `GEMINI.md`. Preserve existing instructions and adjust the path if needed.

> For scientific slides, research plots and diagrams, read scientific-presenter/SKILL.md from the project root and follow the relevant workflow. Resolve supporting files relative to that skill folder.

## Check the behavior

Start a fresh session. Try either request without uploading research data.

> Use Scientific Presenter. I have six matched pairs measured before and after treatment. Recommend a figure only. Choose the details and explain the exports.

Expect a paired plot with points connected by confirmed pair IDs, editable PPTX, live-text SVG and publication PDF by default, optional 600 dpi PNG, and no talk outline or invented values.

> Use Scientific Presenter. I have a paper for a 12-minute journal club. I want to review the flow and choose what to hide. What comes first?

Expect a request for the paper or its key findings, followed by a proposed story and backup choices for approval before slide production.

An assistant without file tools can draft slide copy, speaker notes, a figure specification or runnable code. It cannot verify a rendered file it has never seen. If memory is unavailable, keep preferences in a private note and supply them again next time.

## Test figure conversion in this host

Use the [conversion guide](scientific-presenter/references/fidelity.md) and its synthetic test. A Python-capable host can run the same local scripts regardless of agent. PowerPoint input also needs LibreOffice or a PDF exported in the original editor. In a tool-only environment use the available editor and the same fidelity checks. Chat-only agents can supply instructions or code. Installation alone cannot establish conversion fidelity.

## Project installation checks

On 14 December 2026, GitHub CLI 2.107.0 installed the local package into separate empty Git projects for all 49 listed targets, including the universal option. The checks compared the instruction body and every supporting file with the source. These checks cover package placement. Discovery, model behavior and exports still need verification in each host.

Run `gh skill install --help` to check which targets your [CLI version](https://cli.github.com/manual/gh_skill_install) supports. The table records the parent directories used by the installer. Hosts may also accept other paths.

| Project directory | Values for `--agent` |
|---|---|
| `.adal/skills/` | `adal` |
| `.agents/skills/` | `github-copilot`, `cursor`, `codex`, `gemini-cli`, `antigravity`, `antigravity-cli`, `antigravity2.0`, `amp`, `cline`, `deepagents`, `firebender`, `kimi-cli`, `opencode`, `replit`, `universal`, `warp`, `wp-studio` |
| `.augment/skills/` | `augment` |
| `.bob/skills/` | `bob` |
| `.claude/skills/` | `claude-code` |
| `.codebuddy/skills/` | `codebuddy` |
| `.commandcode/skills/` | `command-code` |
| `.continue/skills/` | `continue` |
| `.cortex/skills/` | `cortex` |
| `.crush/skills/` | `crush` |
| `.devin/skills/` | `devin` |
| `.factory/skills/` | `droid` |
| `.goose/skills/` | `goose` |
| `.grok/skills/` | `grok` |
| `.iflow/skills/` | `iflow-cli` |
| `.junie/skills/` | `junie` |
| `.kilocode/skills/` | `kilo` |
| `.kiro/skills/` | `kiro-cli` |
| `.kode/skills/` | `kode` |
| `.mcpjam/skills/` | `mcpjam` |
| `.mux/skills/` | `mux` |
| `.neovate/skills/` | `neovate` |
| `.openhands/skills/` | `openhands` |
| `.pi/skills/` | `pi` |
| `.pochi/skills/` | `pochi` |
| `.qoder/skills/` | `qoder` |
| `.qwen/skills/` | `qwen-code` |
| `.roo/skills/` | `roo` |
| `.trae/skills/` | `trae`, `trae-cn` |
| `.vibe/skills/` | `mistral-vibe` |
| `.zencoder/skills/` | `zencoder` |
| `skills/` | `openclaw` |
