---
layout: default
title: Documentation and diagram style
track: Authoring
permalink: /STYLE-GUIDE.html
---
# Documentation and diagram style

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md)

Use this guide when adding any course, cheat sheet, or AI system design. The repository's shared Jekyll layout provides consistent navigation, search, section outlines, code blocks, tables and responsive diagrams. GitHub's native Markdown remains usable without a site build.

## Page structure

| Part | Convention |
| --- | --- |
| Frontmatter | `layout: default`, descriptive `title`, `track`, stable `permalink` |
| Heading | One H1; H2 sections; H3 questions or exercises |
| Navigation | Home, AI playbook, relevant sibling guides; add new pages to `_data/navigation.yml` |
| Intro | One paragraph explaining audience and learning outcome |
| Technical sections | Concept → design → trade-offs → evaluation → failure modes |
| Practice | Concrete problem, model answer, follow-up and measurable checkpoint |
| Sources | Official reference links, version assumptions, and testing status |

## Diagram design system

| Semantic role | Fill | Border |
| --- | --- | --- |
| Request / data | `#eaf1fd` | `#5576a3` |
| Compute / service | `#e4f5ef` | `#40836c` |
| Policy / decision | `#fff2d8` | `#b7791f` |
| Denied / failure | `#fde8e8` | `#bb5555` |

```mermaid
flowchart LR
    A["Input"] --> B["Compute"] --> C{"Policy check"}
    C -->|Pass| D["Output"]
    C -->|Fail| E["Safe stop"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class A input;
    class B,D service;
    class C policy;
    class E denied;
```

Colors reinforce roles but labels and arrow directions carry meaning. Use short labels and a separate explanation for accessibility. For security diagrams name trust boundaries and deny outcomes explicitly. For performance use labeled timing phases rather than decorative graphics.

## Reusable agent skill

The canonical skill is `.agents/skills/architecture-diagrams/SKILL.md`. Codex-compatible tools can discover it at the repository root; for a Claude Code project copy it into `.claude/skills/architecture-diagrams/SKILL.md` if needed. For other agents use the workspace-specific skill location documented by the tool. Example prompt: “Use architecture-diagrams to review the secure RAG diagram, verify authorization paths, render it if possible, and report assumptions.”

## Preview and validation

Run `bundle install` then `bundle exec jekyll serve` from the repository root. The site uses a pinned Mermaid browser module via CDN; if unavailable it keeps the fenced diagram source. For offline or stricter supply-chain deployments, vendor a reviewed Mermaid distribution instead. For GitHub Pages use a Jekyll build from the selected branch/root, if enabled by the repository owner. Run `python3 validate_docs.py` before a pull request; it checks local links, navigation targets, frontmatter, and fence balance, not browser rendering or Mermaid syntax.
