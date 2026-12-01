---
layout: default
title: "Google Antigravity CLI Crash Course"
track: "Coding agent courses"
permalink: /ANTIGRAVITY.html
---
# Google Antigravity CLI Crash Course

[Home](README.md) · [AI Systems Interview Playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Style guide](STYLE-GUIDE.md)

[Course index](README.md) · **[Google Antigravity CLI cheat sheet](ANTIGRAVITY-CHEATSHEET.md)** · [Codex course](CODEX.md) · [Claude Code course](CLAUDE-CODE.md)

Explore a repository, edit and verify a shell script, delegate a check, and automate a repeatable task in about 40 minutes.

**[Start the lab](#setup)** · [Try a Google Antigravity CLI skill](#try-a-reusable-skill)

| Level | Checkpoint |
| --- | --- |
| [1 · Explore](#level-1--explore) | Explain the script without changing it |
| [2 · Edit and review](#level-2--edit-and-review) | Review the patch and pass three checks |
| [3 · Agent workflows](#level-3--agent-workflows) | Resume a session and collect an independent finding |
| [4 · Reuse and automate](#level-4--reuse-and-automate) | Invoke a skill and save a report with print mode |

## Setup

You’ll need Git, Bash or Zsh, and a Google account with Antigravity access. Use the installer below on macOS or Linux. The official guide also covers Windows and Google Cloud Shell. [Antigravity CLI setup](https://antigravity.google/docs/cli/tutorial/)

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
agy --version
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
> Run Bash blocks in your shell. Enter quoted prompts and slash commands in the Google Antigravity CLI composer.

**Next → [Level 1 · Explore](#level-1--explore)**

## Level 1 · Explore

Start Google Antigravity CLI in Plan mode. On first launch, follow the Google sign-in prompt and confirm trust for the practice directory.

```bash
agy --mode=plan
```

> Read `greet.sh`. Explain how it uses the first argument and what it prints with no arguments. Cite the relevant line. Leave the file unchanged.

Expect Antigravity to identify `Hello, !` as the no-argument output. Use `/help` to explore available commands. Exit with `/exit` and run `git status --short` in your shell. Empty output means the working tree is clean.

[← Setup](#setup) · **[Next → Edit and review](#level-2--edit-and-review)**

## Level 2 · Edit and review

Start a session in Default mode with a session-only settings override. Review prompts for edits and commands as they appear. [Antigravity execution modes](https://antigravity.google/docs/cli/modes/)

```bash
agy --settings '{"agentMode":""}'
```

> Update only `greet.sh`. A missing argument should print `Hello, stranger!`. Preserve the output for a name and for an explicitly empty argument. Keep the script POSIX-compatible. Run all three cases and report the results.

After the edit, open `/diff` and inspect the patch. Add a line comment if a change needs clarification. Then exit and verify the behavior independently.

```bash
git diff -- greet.sh
test "$(sh greet.sh)" = 'Hello, stranger!' &&
test "$(sh greet.sh Ada)" = 'Hello, Ada!' &&
test "$(sh greet.sh '')" = 'Hello, !' &&
printf 'All three checks passed.\n'
```

```mermaid
flowchart LR
    A[Define acceptance checks] --> B[Ask Antigravity for a scoped patch]
    B --> C[Inspect the diff and run checks]
    C --> D{Checks pass?}
    D -->|Yes| E[Review and commit when ready]
    D -->|No| F[Share the failing command and output]
    F --> B
```

[← Explore](#level-1--explore) · **[Next → Agent workflows](#level-3--agent-workflows)**

## Level 3 · Agent workflows

1. **Plan.** For a multi-file task, start in Plan mode and ask for the files to change, the expected behavior, and the exact verification commands. Review the plan before letting Antigravity edit.
2. **Steer.** If a test fails, share the command and output. Ask Antigravity to reproduce it, explain the cause, apply a scoped fix, and rerun the check.
3. **Resume.** Before pausing, ask Antigravity to summarize the patch, completed checks, and the next unfinished step. Check `git status --short`, then launch `agy` from the practice repository and use `/resume` to select the editing session.
4. **Review.** Ask for the commands actually run, their results, and any checks still pending. Read the diff and decide whether to commit.

### Delegate a check

Reopen the Level 2 session with `/resume` and try this prompt while the patch is uncommitted.

> Ask one subagent to inspect the `greet.sh` diff for behavior changes and another to run the three greeting checks. Keep the working tree unchanged. Wait for both, then combine their findings and list any discrepancies.

Open `/agents` to inspect the delegated threads. Use `/tasks` for logs from background shell commands. If delegation is unavailable, ask Antigravity to run both checks in sequence. For parallel edits, give agents separate Git worktrees and verify the combined patch after integration. [Antigravity subagents](https://antigravity.google/docs/subagents?tab=cli)

[← Edit and review](#level-2--edit-and-review) · **[Next → Reuse and automate](#level-4--reuse-and-automate)**

## Level 4 · Reuse and automate

### Set repository guidance

Exit Google Antigravity CLI with `/exit`. In the practice repository, create a root `AGENTS.md` with conventions for future sessions. [Antigravity workspace rules](https://antigravity.google/docs/rules/)

```markdown
# Repository guidance

- Keep shell scripts POSIX-compatible.
- Use the greeting verification skill when checking changes to greet.sh.
```

### Try a reusable skill

Copy the shared [`verify-greeting` skill](examples/verify-greeting/SKILL.md) into Google Antigravity CLI’s project skills directory. Run this block from the shell in the practice repository.

```bash
mkdir -p .agents/skills/verify-greeting
cp "$course_dir/examples/verify-greeting/SKILL.md" .agents/skills/verify-greeting/
agy --settings '{"agentMode":""}'
```

Run `/skills` to confirm that the skill is loaded, then enter `/verify-greeting` in the composer. Review any shell command prompts. After Level 2, the report should show three passing cases and leave the working tree as it was before invocation. [Google’s Antigravity CLI skills lab](https://codelabs.developers.google.com/antigravity/how-to-create-agent-skills-for-antigravity-cli)

### Run from a script

Exit the session. Use print mode to summarize the script and save the response. The shell supplies the script as part of the prompt, so the task needs no tool calls.

```bash
summary_file=$(mktemp)
agy --mode=plan -p "Explain the output for missing, named, and empty arguments from this script. Use only the text provided and make no edits.
$(cat greet.sh)" > "$summary_file" &&
cat "$summary_file"
```

Use `--output-format json` for machine-readable output. Check the exit status, stderr, and result in automation. A tool denied by permission policy can produce a stderr notice alongside a successful exit. [Antigravity headless mode](https://antigravity.google/docs/cli/headless/)

[← Agent workflows](#level-3--agent-workflows) · **[Open the Google Antigravity CLI cheat sheet](ANTIGRAVITY-CHEATSHEET.md)** · [Course index](README.md)
