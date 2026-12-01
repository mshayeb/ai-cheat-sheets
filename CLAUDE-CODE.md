---
layout: default
title: "Claude Code Crash Course"
track: "Coding agent courses"
permalink: /CLAUDE-CODE.html
---
# Claude Code Crash Course

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Claude Code cheat sheet](CLAUDE-CHEATSHEET.md)** · [Codex course](CODEX.md) · [Antigravity course](ANTIGRAVITY.md)

Explore a repository, edit and verify a shell script, delegate a check, and automate a repeatable task in about 40 minutes.

**[Start the lab](#setup)** · [Try a Claude Code skill](#try-a-reusable-skill)

| Level | Checkpoint |
| --- | --- |
| [1 · Explore](#level-1--explore) | Explain the script without changing it |
| [2 · Edit and review](#level-2--edit-and-review) | Review the patch and pass three checks |
| [3 · Agent workflows](#level-3--agent-workflows) | Resume a session and collect an independent finding |
| [4 · Reuse and automate](#level-4--reuse-and-automate) | Invoke a skill and save a report with print mode |

## Setup

You’ll need Git, Bash or Zsh, and Claude Code access. On macOS, Linux, or WSL, use the official installer or choose a platform-specific method. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart)

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Run this block from a local copy of the course directory. It saves the path to the shared skill and starts a fresh practice repository. Keep the same terminal open for the rest of the track.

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

You should see `Hello, Ada!`. If Git requests an author identity, set your Git name and email before retrying the commit.

> [!TIP]
> Run Bash blocks in your shell. Enter quoted prompts and slash commands in the Claude Code composer.

**Next → [Level 1 · Explore](#level-1--explore)**

## Level 1 · Explore

Start Claude Code in Plan mode. On first launch, follow the sign-in prompt.

```bash
claude --permission-mode plan
```

> Read `greet.sh`. Explain how it uses the first argument and what it prints with no arguments. Cite the relevant line. Leave the file unchanged.

Expect Claude to identify `Hello, !` as the no-argument output. Use `/help` to explore available commands. Exit with `/exit` and run `git status --short` in your shell. Empty output means the working tree is clean.

[← Setup](#setup) · **[Next → Edit and review](#level-2--edit-and-review)**

## Level 2 · Edit and review

Start a session in the default permission mode. Review prompts for edits and commands as they appear. [Claude Code permissions](https://code.claude.com/docs/en/permissions)

```bash
claude --permission-mode default
```

> Update only `greet.sh`. A missing argument should print `Hello, stranger!`. Preserve the output for a name and for an explicitly empty argument. Keep the script POSIX-compatible. Run all three cases and report the results.

After the edit, ask Claude to inspect the uncommitted diff against those requirements. Then exit and verify the behavior independently.

```bash
git diff -- greet.sh
test "$(sh greet.sh)" = 'Hello, stranger!' &&
test "$(sh greet.sh Ada)" = 'Hello, Ada!' &&
test "$(sh greet.sh '')" = 'Hello, !' &&
printf 'All three checks passed.\n'
```

```mermaid
flowchart LR
    A[Define acceptance checks] --> B[Ask Claude for a scoped patch]
    B --> C[Inspect the diff and run checks]
    C --> D{Checks pass?}
    D -->|Yes| E[Review and commit when ready]
    D -->|No| F[Share the failing command and output]
    F --> B
```

[← Explore](#level-1--explore) · **[Next → Agent workflows](#level-3--agent-workflows)**

## Level 3 · Agent workflows

1. **Plan.** For a multi-file task, start in Plan mode and ask for the files to change, the expected behavior, and the exact verification commands. Review the plan before letting Claude edit.
2. **Steer.** If a test fails, share the command and output. Ask Claude to reproduce it, explain the cause, apply a scoped fix, and rerun the check.
3. **Resume.** Before pausing, ask Claude to summarize the patch, completed checks, and the next unfinished step. Check `git status --short`, then run `claude --continue` from the same directory to reopen the latest conversation there.
4. **Review.** Ask for the commands actually run, their results, and any checks still pending. Read the diff and decide whether to commit.

### Delegate a check

Reopen the Level 2 session with `claude --continue` and try this prompt while the patch is uncommitted.

> Ask the built-in Explore subagent to inspect `greet.sh` and explain how it distinguishes missing and empty arguments. Meanwhile, run the three greeting checks in this session. Keep the working tree unchanged. Combine the subagent’s finding with the command outputs and report any discrepancy.

Explore is suited to read-only inspection. If delegation is unavailable, ask Claude to inspect the script and run the cases in sequence. For larger tasks, repository-specific subagents can live in `.claude/agents/`. If sessions need to edit independently, use separate Git worktrees and verify the combined patch after integration. [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)

[← Edit and review](#level-2--edit-and-review) · **[Next → Reuse and automate](#level-4--reuse-and-automate)**

## Level 4 · Reuse and automate

### Set repository guidance

Exit Claude Code with `/exit`. In the practice repository, create a root `CLAUDE.md` with conventions for future sessions. [Claude Code project memory](https://code.claude.com/docs/en/memory)

```markdown
# Repository guidance

- Keep shell scripts POSIX-compatible.
- Use the greeting verification skill when checking changes to greet.sh.
```

### Try a reusable skill

Copy the shared [`verify-greeting` skill](examples/verify-greeting/SKILL.md) into Claude Code’s project skills directory. Run this block from the shell in the practice repository.

```bash
mkdir -p .claude/skills/verify-greeting
cp "$course_dir/examples/verify-greeting/SKILL.md" .claude/skills/verify-greeting/
claude --permission-mode default
```

In Claude Code, enter `/verify-greeting`. Review any shell command prompts. After Level 2, the report should show three passing cases and leave the working tree as it was before invocation. [Claude Code skills](https://code.claude.com/docs/en/skills)

### Run from a script

Exit the session. Use print mode to read the script and save a report. This example limits built-in tools to `Read` and denies MCP tools.

```bash
summary_file=$(mktemp)
claude -p --tools "Read" --disallowedTools "mcp__*" \
  "Read greet.sh. Explain its output for missing, named, and explicitly empty arguments." > "$summary_file" &&
cat "$summary_file"
```

Use `--output-format json` for a structured response envelope. Check the exit status before consuming the output in a script. [Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference)

[← Agent workflows](#level-3--agent-workflows) · **[Open the Claude Code cheat sheet](CLAUDE-CHEATSHEET.md)** · [Course index](README.md)
