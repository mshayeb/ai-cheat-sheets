---
name: architecture-diagrams
description: Create or review accessible, consistent Mermaid architecture, data-flow, sequence, state-machine, and ML pipeline diagrams for this repository. Use whenever a technical guide adds or changes a system diagram.
---
# Architecture diagrams

1. Read `STYLE-GUIDE.md`, nearby page diagrams, and the actual source or design. Decide what question the diagram answers. Distinguish implemented systems from proposals.
2. Pick one view: `flowchart LR` for pipeline, `flowchart TD` for branching, `sequenceDiagram` for request timing and enforcement, or `stateDiagram-v2` for lifecycle. Split diagrams with more than about 12–15 nodes into focused views.
3. Use stable node IDs, quoted descriptive labels, explicit arrow direction and labels for allow/deny, boundaries via `subgraph`, and a short prose description immediately below. Use line breaks sparingly. Do not imply a security boundary merely through color.
4. For flowcharts use the shared palette below, adding only classes that appear. Keep dark text on pale fills for both GitHub themes. Avoid icon fonts, remote assets, raw HTML, click callbacks, CSS animation, and Mermaid initialization directives. Use the site's shared renderer and keep fenced source as a fallback.
5. Validate that every edge names an existing node, every deny path stops side effects, and the trust boundary matches the actual deployment. Render on GitHub or with a pinned Mermaid CLI if available; inspect mobile width, labels, contrast, and syntax. If rendering cannot be tested, say so.
6. Return the diagram, a one-paragraph interpretation, assumptions, and checks performed. Never claim measured performance or verified isolation without evidence.

```mermaid
flowchart TD
    U["Authenticated user"] --> R["Policy-aware router"]
    R --> P["Planner: proposes typed action"]
    P --> G{"Authorization"}
    G -->|Allow| E["Constrained executor"]
    G -->|Deny| D["Audit and safe stop"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class U,R input;
    class P,E service;
    class G policy;
    class D denied;
```

The authenticated user supplies a request, not permissions. Authorization gates the executor, and denial terminates the action.
