---
layout: default
title: "Codex CLI Crash Course"
track: "Coding agent courses"
permalink: /CODEX.html
---
# Codex CLI Crash Course

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Codex cheat sheet](CHEATSHEET.md)** · [Claude Code course](CLAUDE-CODE.md) · [Antigravity course](ANTIGRAVITY.md)

Explore a repository, make and verify an edit, steer an agent, and turn a repeatable task into a skill. Work through one small shell script in about 40 minutes.

**[Start the lab](#setup)** · [Open the cheat sheet](CHEATSHEET.md) · [Try a Codex skill](#try-a-reusable-skill)

| Level | Skills | Checkpoint |
| --- | --- | --- |
| [1 · Explore](#level-1--explore) | Install, sign in, and scope a prompt | Explain what a script does with no working-tree changes |
| [2 · Edit and review](#level-2--edit-and-review) | Set acceptance criteria, run checks, and inspect a diff | Verify a small change and review the patch |
| [3 · Agent workflows](#level-3--agent-workflows) | Plan, steer, resume, and delegate | Collect evidence for a change and decide whether it is ready |
| [4 · Reuse and automate](#level-4--reuse-and-automate) | Install a repository skill and run a non-interactive task | Get a verification report and save a read-only summary |

## Setup

You’ll need Git, a Bash or Zsh terminal, and a Codex sign-in. With Node.js and npm installed, run the following. For other installation methods and platforms, see the [official CLI guide](https://learn.chatgpt.com/docs/codex/cli).

```bash
npm install -g @openai/codex
codex --version
codex login
codex login status
```

From a local copy of this course, run the block below in the directory containing this README. It saves the course path for Level 4 and creates a separate practice repository. Keep using the same terminal throughout the lab.

```bash
course_dir="$PWD"
practice_dir=$(mktemp -d)
cd "$practice_dir"
git init
cat > greet.sh <<'SH'
#!/usr/bin/env sh
printf 'Hello, %s!\n' "$1"
SH
git add greet.sh
git commit -m "Add greeting script"
sh greet.sh Ada
```

You should see `Hello, Ada!`. If Git asks for an author identity, configure your Git name and email before retrying the baseline commit.

> [!TIP]
> Run fenced Bash blocks in your shell. Enter prompts and slash commands such as `/status` in the Codex composer.

**[Next → Explore](#level-1--explore)**

## Level 1 · Explore

Start a read-only session from the practice repository.

```bash
codex --sandbox read-only --ask-for-approval never
```

Paste this prompt **inside Codex**.

> Read `greet.sh`. Explain how it uses its first argument and what it prints when called with no arguments. Cite the relevant line. Make no edits.

You should find that the script prints `Hello, !` without an argument. Try `/status` in the Codex composer to inspect the session. Exit with `/exit`, then run `git status --short` in your shell. Empty output means the working tree is clean.

[← Setup](#setup) · **[Next → Edit and review](#level-2--edit-and-review)**

## Level 2 · Edit and review

Give Codex write access to the practice workspace and allow it to request approval when needed.

```bash
codex --sandbox workspace-write --ask-for-approval on-request
```

Paste this prompt inside Codex.

> Update only `greet.sh` so that no argument prints `Hello, stranger!` and an explicit name still works. An explicitly empty argument should still print `Hello, !`. Keep the script POSIX-compatible. Run all three cases and report the results.

Run `/review` inside Codex and select the uncommitted changes. Then exit and check the patch and behavior yourself.

```bash
git diff -- greet.sh
test "$(sh greet.sh)" = 'Hello, stranger!' &&
test "$(sh greet.sh Ada)" = 'Hello, Ada!' &&
test "$(sh greet.sh '')" = 'Hello, !' &&
printf 'All three checks passed.\n'
```

Use this loop on real tasks too. Specific acceptance criteria give you something to verify.

```mermaid
flowchart LR
    A[Define expected behavior] --> B[Ask Codex for a scoped change]
    B --> C[Run checks and read the diff]
    C --> D{Meets the criteria?}
    D -->|Yes| E[Commit when ready]
    D -->|Needs changes| B
```

[← Explore](#level-1--explore) · **[Next → Agent workflows](#level-3--agent-workflows)**

## Level 3 · Agent workflows

Codex can read files, edit them, and run commands in one session. You set the scope, review decisions that affect the task, and decide when the result is ready.

### Plan, steer, and resume

1. **Define the outcome.** Include the starting files, expected behavior, constraints, and checks. For an unfamiliar or multi-file change, use `/plan` and ask for the affected files, implementation steps, and verification commands before approving implementation.
2. **Steer with evidence.** If a check fails, give Codex the exact command and output. Ask it to reproduce the failure, explain the cause, apply a scoped fix, and rerun the check. If the fix requires expanding the scope, ask for a revised plan first.
3. **Resume with a checkpoint.** Before pausing, ask Codex to summarize changed files, checks run, open decisions, and the next action. Resume from the same directory with `codex resume`. Check `git status --short` before continuing because the working tree may have changed since the previous session.
4. **Close with evidence.** Ask for the files changed, commands actually run, their results, and any checks still pending. Read `/diff` and use `/review` for a second pass before committing.

### Delegate independent checks

Try this after Level 2. Resume the editing session, then paste the following prompt. Each subagent gets a distinct question and returns findings while the main agent coordinates the work.

> Keep this pass read-only. Ask one subagent to inspect the `greet.sh` diff for behavior changes. Ask another to run the missing, named, and empty argument cases and capture their outputs. Wait for both. Summarize any discrepancies, cite the relevant lines, and list the commands and results.

If your CLI offers `/subagents`, use it to inspect the individual threads. Compare the combined report against the three acceptance checks from Level 2. If delegation is unavailable, ask the current agent to perform both checks in sequence. [Official subagents guide](https://learn.chatgpt.com/docs/agent-configuration/subagents)

On larger tasks, give one agent ownership of a shared patch. When independent agents need to make edits in parallel, use separate Git worktrees and review the combined diff and test results after integration.

[← Edit and review](#level-2--edit-and-review) · **[Next → Reuse and automate](#level-4--reuse-and-automate)**

## Level 4 · Reuse and automate

### Set repository guidance

Put conventions that apply across tasks in a root `AGENTS.md`. Codex reads it when starting a new session. In the practice repo, create that file with the following content.

```markdown
# Repository guidance

- Keep shell scripts POSIX-compatible.
- Use the greeting verification skill when checking changes to greet.sh.
```

See [how Codex discovers repository guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

### Try a reusable skill

A skill is a named workflow with its own instructions. The example [`verify-greeting` skill](examples/verify-greeting/SKILL.md) defines the three lab checks and the report to return. Read it, then copy it into the practice repository’s discovery directory and launch Codex.

```bash
mkdir -p .agents/skills/verify-greeting
cp "$course_dir/examples/verify-greeting/SKILL.md" .agents/skills/verify-greeting/
codex --sandbox read-only --ask-for-approval never
```

Type `$` in the composer and select `verify-greeting`. Add the request below and submit it.

> Verify the current greeting behavior and report the results.

The report should show three passing cases after Level 2. If the skill is missing from the picker, confirm that you launched Codex from the practice repository and that `.agents/skills/verify-greeting/SKILL.md` exists. See the [official skills guide](https://learn.chatgpt.com/docs/build-skills).

### Run from a script

Exit Codex with `/exit`, then run a one-shot task from your shell. This example saves the final message to a temporary file while keeping Codex’s shell commands read-only.

```bash
summary_file=$(mktemp)
codex exec --sandbox read-only -o "$summary_file" \
  "Read AGENTS.md and greet.sh. Summarize the script's behavior and list the verification commands. Make no edits." &&
cat "$summary_file"
```

Check that the summary names all three cases and that `git status --short` shows only your intended changes. For tooling that consumes progress events, add `--json` to emit a JSON Lines stream. See the [non-interactive mode guide](https://learn.chatgpt.com/docs/non-interactive-mode).

[← Agent workflows](#level-3--agent-workflows) · **[Open the Codex cheat sheet](CHEATSHEET.md)** · [Course index](README.md)

## References

- [Codex CLI cheat sheet](CHEATSHEET.md)
- [Official Codex CLI guide](https://learn.chatgpt.com/docs/codex/cli)
- [Official commands and flags](https://learn.chatgpt.com/docs/developer-commands?surface=cli)

Command syntax checked against Codex CLI 0.172.0. Use `codex --help` and the in-session `/` menu to check your installed version.
