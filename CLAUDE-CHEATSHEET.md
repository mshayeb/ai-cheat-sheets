---
layout: default
title: "Claude Code Cheat Sheet"
track: "Coding agent quick reference"
permalink: /CLAUDE-CHEATSHEET.html
---
# Claude Code Cheat Sheet

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Claude Code course](CLAUDE-CODE.md)** · [Codex cheat sheet](CHEATSHEET.md) · [Antigravity cheat sheet](ANTIGRAVITY-CHEATSHEET.md)

[Terminal](#terminal-commands) · [Inside Claude Code](#inside-claude-code) · [Permissions](#permissions) · [Agent workflow](#agent-workflow) · [Skills](#skills-and-project-guidance)

## Terminal commands

| I want to… | Command |
| --- | --- |
| Check the installed version or see options | `claude --version` · `claude --help` |
| Sign in | `claude auth login` |
| Start an interactive session | `claude "Explain how this project starts"` |
| Explore and plan | `claude --permission-mode plan` |
| Continue the latest conversation in this directory | `claude --continue` |
| Resume by picker, name, or ID | `claude --resume` · `claude --resume "session-name"` |
| Branch the latest conversation | `claude --continue --fork-session` |
| Start in a separate Git worktree | `claude --worktree my-task` |
| Print a response and exit | `claude -p "Summarize this project"` |
| Return a JSON envelope | `claude -p --output-format json "Summarize this project"` |

## Inside Claude Code

| Action | Command |
| --- | --- |
| See available commands | `/help` |
| Inspect status | `/status` |
| View or adjust permission rules | `/permissions` |
| Switch permission mode | `Shift+Tab` |
| Change model | `/model` |
| Start a fresh conversation | `/clear` |
| Summarize earlier context | `/compact` |
| Resume a saved conversation | `/resume` |
| Exit to the shell | `/exit` |

## Permissions

| Mode | Use when… |
| --- | --- |
| `plan` | You want investigation and a proposed plan before file edits |
| `default` | You want to review permission prompts as they arise |
| `acceptEdits` | You want to auto-approve file edits covered by the mode |

Project settings and managed policies can affect tool access. [Permission modes and rules](https://code.claude.com/docs/en/permissions)

## Agent workflow

| Step | Prompt or action |
| --- | --- |
| Scope | “Change only this file. Preserve these behaviors. Run these checks.” |
| Steer | “Here is the failing command and output. Explain the cause and rerun after a scoped fix.” |
| Delegate | “Ask Explore to inspect the code path and return findings with file references.” |
| Review | “Inspect the uncommitted diff. Report any behavior changes and checks still pending.” |

[Try the delegation exercise](CLAUDE-CODE.md#delegate-a-check)

## Skills and project guidance

| Purpose | Location or command |
| --- | --- |
| Repository conventions | `CLAUDE.md` |
| A reusable project workflow | `.claude/skills/<name>/SKILL.md` |
| Run the lab skill in a session | `/verify-greeting` |
| A reusable project subagent | `.claude/agents/<name>.md` |

[Try the skill](CLAUDE-CODE.md#try-a-reusable-skill) · [Official Claude Code commands](https://code.claude.com/docs/en/commands)
