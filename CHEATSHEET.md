---
layout: default
title: "Codex CLI Cheat Sheet"
track: "Coding agent quick reference"
permalink: /CHEATSHEET.html
---
# Codex CLI Cheat Sheet

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Codex course](CODEX.md)** · [Claude Code cheat sheet](CLAUDE-CHEATSHEET.md) · [Antigravity cheat sheet](ANTIGRAVITY-CHEATSHEET.md)

[Terminal](#terminal-commands) · [Slash commands](#inside-an-interactive-session) · [Permissions](#permissions) · [Agent workflow](#agent-workflow) · [Skills](#skills)

## Terminal commands

Run these in your shell. Start from the repository you want Codex to work in.

| I want to… | Command |
| --- | --- |
| Check my version or list commands | `codex --version` · `codex --help` |
| Sign in or check sign-in status | `codex login` · `codex login status` |
| Start an interactive session with a prompt | `codex "Explain how this project starts"` |
| Start in a different directory | `codex -C ./my-project` |
| Resume a conversation | `codex resume` · `codex resume --last` |
| Branch off a previous conversation | `codex fork` · `codex fork --last` |
| Review local changes | `codex review --uncommitted` |
| Review against a local base branch | `codex review --base main` |
| Run a one-shot task | `codex exec "Summarize the project layout"` |
| Emit JSON Lines events | `codex exec --json "Summarize the project layout"` |
| Save the final response | `codex exec -o summary.txt "Summarize the project layout"` |

## Inside an interactive session

Type `/` to see the commands available in your version.

| Command | Use it to… |
| --- | --- |
| `/status` | Inspect session details |
| `/permissions` | View or change the session’s permission preset |
| `/model` | Pick an available model |
| `/plan` | Work out an approach before implementation |
| `/diff` | Inspect working-tree changes in the session |
| `/review` | Start a code review |
| `/subagents` | Inspect or switch to a delegated agent thread, when available |
| `/compact` | Summarize the conversation to free context |
| `/new` | Start a fresh conversation |
| `/exit` | Return to the shell |

## Permissions

The sandbox limits what Codex’s shell commands can do. The approval policy controls when Codex can ask you to authorize a command.

```bash
# Explore with no approval prompts.
codex --sandbox read-only --ask-for-approval never

# Allow edits in the workspace and approval requests when needed.
codex --sandbox workspace-write --ask-for-approval on-request
```

## Prompt patterns

| Task | Paste into Codex |
| --- | --- |
| Understand | Read `greet.sh`. Explain how it handles a missing argument and cite the relevant line. |
| Change | Update only `greet.sh`. A missing name should print `Hello, stranger!`. Preserve named and explicitly empty greetings. |
| Verify | Run the missing, named, and empty argument cases. Report which commands ran and whether each passed. |
| Recover from a failure | Rerun the failing command below. Explain the cause, fix it within scope, and verify the result. |
| Delegate | Have separate subagents inspect the diff and run the checks. Keep both read-only and combine their findings. |

## Agent workflow

| Stage | What to ask for or check |
| --- | --- |
| Plan | Affected files, acceptance criteria, and verification commands |
| Implement | A scoped patch and evidence from the agreed checks |
| Resume | Current Git status, previous results, and the next unfinished step |
| Review | The diff, issues found, and checks still pending |

[Agent workflow lesson and delegation exercise](CODEX.md#level-3--agent-workflows)

## Where to put instructions

| Scope | Location |
| --- | --- |
| This task | The prompt |
| Repository conventions and test commands | `AGENTS.md` |
| A repeatable workflow | A skill’s `SKILL.md` |
| Personal defaults | `~/.codex/config.toml` |

## Skills

| Action | How |
| --- | --- |
| Share a workflow with the repository | Add `.agents/skills/<name>/SKILL.md` with `name` and `description` frontmatter |
| Select a skill inside Codex | Type `$` and pick the skill by name |
| Draft a skill from a recurring task | Select `$skill-creator` and describe the trigger, steps, and expected output |

[Try the greeting verification skill](CODEX.md#try-a-reusable-skill)

If a flag fails, compare `codex --version` with the [official command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli) and run `codex <subcommand> --help` for your installed version.
