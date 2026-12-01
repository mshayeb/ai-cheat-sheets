---
name: verify-greeting
description: Verify the three greeting cases for greet.sh in the Codex CLI crash course practice repo. Use after edits to the lab script or when checking its behavior.
---

# Verify the lab greeting

Run each command from the practice repository root and compare its output and exit status. A case passes when the command exits successfully and prints the expected greeting.

| Case | Command | Expected output |
| --- | --- | --- |
| Missing argument | `sh greet.sh` | `Hello, stranger!` |
| Named argument | `sh greet.sh Ada` | `Hello, Ada!` |
| Explicitly empty argument | `sh greet.sh ''` | `Hello, !` |

Report each command, its observed output, and whether it passed. If `greet.sh` is missing or a command cannot run, report the blocker and any cases skipped. Keep the working tree unchanged.
