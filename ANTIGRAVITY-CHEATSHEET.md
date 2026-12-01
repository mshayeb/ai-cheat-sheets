---
layout: default
title: "Google Antigravity CLI Cheat Sheet"
track: "Coding agent quick reference"
permalink: /ANTIGRAVITY-CHEATSHEET.html
---
# Google Antigravity CLI Cheat Sheet

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Antigravity course](ANTIGRAVITY.md)** · [Codex cheat sheet](CHEATSHEET.md) · [Claude Code cheat sheet](CLAUDE-CHEATSHEET.md)

[Terminal](#terminal-commands) · [Inside the CLI](#inside-the-cli) · [Permissions](#permissions) · [Agent workflow](#agent-workflow) · [Skills](#skills-and-workspace-rules)

## Terminal commands

| I want to… | Command |
| --- | --- |
| Check the installed version or flags | `agy --version` · `agy --help` |
| Start an interactive session | `agy` |
| Inspect and plan before editing | `agy --mode=plan` |
| Continue the latest conversation | `agy --continue` |
| Resume a specific conversation | `agy --conversation <id>` |
| List saved conversations | `agy conversations list` |
| See available models or agents | `agy models` · `agy agents` |
| Print a response and exit | `agy -p "Summarize this project"` |
| Return machine-readable output | `agy --output-format json -p "Summarize this project"` |

## Inside the CLI

| Action | Command |
| --- | --- |
| Show commands and shortcuts | `/help` |
| Switch execution mode | `Shift+Tab` |
| Inspect edits and leave line comments | `/diff` |
| Pick a saved conversation | `/resume` |
| View delegated agent threads | `/agents` |
| Monitor background shell tasks | `/tasks` |
| Inspect settings | `/config` |
| Browse or reload skills | `/skills` · `/skills reload` |
| Exit to the shell | `/exit` |

## Permissions

| Mode | Behavior |
| --- | --- |
| Default | Review actions that require approval. Choose it in the mode selector or launch with `agy --settings '{"agentMode":""}'`. |
| Plan | Investigate the workspace and propose steps before editing. |
| Accept edits | Approve workspace edits automatically. Command approval still follows permission rules. |
| Auto | Approve workspace edits and many safe commands automatically. Availability depends on the platform and account. |

Terminal sandboxing controls where and how commands run. Use it with the execution mode that fits the task. [Antigravity execution modes](https://antigravity.google/docs/cli/modes/)

## Agent workflow

| Step | Prompt or action |
| --- | --- |
| Plan | “Identify affected files, constraints, and verification commands.” |
| Edit | “Change only this file. Preserve these behaviors and run these checks.” |
| Delegate | “Give separate subagents the diff review and the test run. Keep both read-only and combine their findings.” |
| Review | Open `/diff`, compare the patch to the acceptance checks, and verify any pending cases. |

[Try the delegation exercise](ANTIGRAVITY.md#delegate-a-check)

## Skills and workspace rules

| Purpose | Location or command |
| --- | --- |
| Repository conventions | `AGENTS.md` |
| Reusable workspace procedure | `.agents/skills/<name>/SKILL.md` |
| Find the skill in your session | `/skills` |
| Run the lab skill | `/verify-greeting` |
| Edit persistent CLI settings | `~/.gemini/antigravity-cli/settings.json` |

[Try the skill](ANTIGRAVITY.md#try-a-reusable-skill) · [Official Antigravity CLI reference](https://antigravity.google/docs/cli/reference)
