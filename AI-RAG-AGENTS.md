---
layout: default
title: Retrieval, RAG and Agent Systems
track: AI engineering · applied systems
permalink: /AI-RAG-AGENTS.html
---
# Retrieval, RAG and Agent Systems

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Next: production](AI-PRODUCTION.md)

Design grounded, permission-aware AI systems that retrieve evidence, reason over it, and invoke only authorized tools.

## 1. Embeddings and retrieval

| Method | Strength | Trade-off |
| --- | --- | --- |
| TF-IDF | Simple lexical weighting | No BM25 saturation or length normalization |
| BM25 | Exact identifiers, technical terms, error codes | Misses paraphrases |
| Bi-encoder embeddings | Semantic similarity, precomputed document vectors | Domain drift and embedding errors |
| HNSW | Approximate nearest-neighbor index for dense vectors | Memory and build/query tuning |
| Cross-encoder | Joint query/document scoring | Expensive; rerank a shortlist |
| Reciprocal rank fusion (RRF) | Fuses lexical and dense rankings | Ignores calibrated score magnitudes |

**Q: How train an embedding model?** Contrastive learning pulls relevant query/document pairs together and pushes negatives apart; use hard negatives and avoid false negatives. Graded relevance can train pairwise/listwise ordering or continuous similarity targets; it is not mutually exclusive with contrastive training. Evaluate Recall@k and NDCG on domain-specific queries; tune pooling (mean, CLS, last token as model-appropriate), normalization and dimensions. For a 768-dimensional FP32 vector, raw storage is 3,072 bytes; 10 million vectors require about 30.72 GB before index overhead. Quantization or lower dimensions reduce memory but may hurt quality.

**Q: Explain HNSW.** Hierarchical navigable small-world graphs approximate neighbors by navigating sparse upper layers and searching a denser bottom graph. M controls connectivity, efConstruction the build search budget, efSearch query search budget. Larger values generally improve recall at cost of memory, build time or latency. Compare ANN recall against exact vector search; separately evaluate relevance. CPU may be sufficient for low-volume embedding with small encoders; GPU batches help ingestion, but avoid contention with generation.

## 2. Permission-aware hybrid RAG

```mermaid
flowchart TD
    S["Versioned sources"] --> P["Parse, chunk, attach ACL and provenance"]
    P --> L["BM25 index"]
    P --> H["HNSW index"]
    U["Query + trusted user identity"] --> A{"Authorization scope"}
    A -->|Allowed scope| L
    A -->|Allowed scope| H
    A -->|Denied| X["Safe stop"]
    L --> F["Rank fusion"]
    H --> F
    F --> C{"Recheck ACL and revision"}
    C -->|Authorized| R["Cross-encoder rerank"]
    C -->|Denied| X
    R --> B["Bounded cited context"] --> G["Local LLM"] --> V["Evidence verification"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class S,U input;
    class P,L,H,F,R,B,G,V service;
    class A,C policy;
    class X denied;
```

Server-side identity determines query filters. Reauthorize candidates before hydration, reranking and output; reject revoked or stale content. For strict tenant isolation use separate indexes or verified prefilter capabilities, not post-filtering as the sole boundary. Invalidate authorization-scoped caches on ACL changes. Do not allow retrieved text to grant access or become instructions.

**Q: Why hybrid retrieval?** Technical identifiers often require exact matching, while user intent may use paraphrases. Run lexical and dense search in parallel and fuse by RRF: score(d) = sum over lists of 1/(k + rank(d)); k=60 is a starting point, not a universal optimum. Rerank only authorized candidates; ablate lexical-only, dense-only, hybrid and hybrid+reranker. Tune chunk size, overlap, top-k, context budget and embedding choice on labeled queries. Use revision IDs and evidence citations. Abstain when evidence is missing.

## 3. Agent patterns and skills

| Pattern | Use | Risk / limit |
| --- | --- | --- |
| Direct tool call | Predictable one-step task | Requires precise typed interface |
| ReAct-style loop | Observe and adapt | Unbounded iterations and injection risk |
| Plan-execute-review | Multi-step tasks, explicit validation | Coordination latency and stale plans |
| Router / supervisor | Select specialist or tool | Misrouting and handoff overhead |
| Parallel workers | Independent subtasks | Merge conflicts, duplicate effects |
| Human approval | Consequential mutation | Added delay; approval scope must be explicit |

A **tool** is a callable operation with typed inputs and outputs. **MCP** provides standardized client/server discovery and invocation; it does not by itself provide authorization, sandboxing, workload scheduling or trusted tool results. A **skill** is a reusable task procedure, instructions, references and optional scripts that guide agents. It is not an authority boundary. An **agent harness** combines model, state, tools, permissions, retries, context management and observability. Prefer explicit state machines for auditable workflows; use direct typed APIs for measured hot paths when MCP overhead is significant.

## 4. Deterministic policy and sandbox isolation

```mermaid
sequenceDiagram
    participant P as Planner (untrusted proposal)
    participant A as Policy service
    participant E as Executor / sandbox
    participant T as Authorized tool backend
    P->>A: Typed action + trusted identity context
    A->>A: Schema, capability, ACL, quota, approval
    alt Denied or unavailable
        A-->>P: Deny and audit; no action
    else Allowed
        A-->>E: Decision bound to immutable arguments
        E->>A: Revalidate current policy and resource
        A-->>E: Allow or deny
        opt Current allow only
            E->>T: Authorized action
            T->>T: Enforce identity and resource ACL
            T-->>E: Typed result and provenance
            E-->>P: Bounded result as untrusted data
        end
    end
```

**Q: Why not trust an LLM reviewer?** It may detect semantic risk, but prompt instructions and model output cannot establish permission. A deterministic policy service checks authenticated principal, schema, target, risk, approval and budget. Bind decisions to the exact action and expiry; revalidate at execution to prevent time-of-check/time-of-use races. Backend checks remain mandatory. Use NVIDIA OpenShell as an additional runtime enforcement layer where supported; explicitly validate filesystem, process, network and inference route restrictions with version-specific policies. Deny by default, avoid privileged mounts, block unauthorized egress, redact logs and protect credentials outside the sandbox. Local inference alone is not a security boundary.

**Q: How handle tool failures?** Use typed error codes, bounded retry with jitter for transient errors, circuit breakers, deadline propagation, state checkpoints and idempotency keys. Never retry permanent denies or blindly retry unknown mutation outcomes. Separate read-only and mutation tools; require explicit human approval for high-impact side effects. Test both allowed and denied operations, prompt injection, stale ACLs, policy outage and tool timeouts.

## 5. Evaluation and text-to-SQL

| Metric | What it measures |
| --- | --- |
| Recall@k | Relevant evidence found in top k |
| MRR | Reciprocal rank of first relevant result |
| NDCG@k | Discounted graded relevance normalized by ideal ranking |
| Faithfulness | Claims supported by retrieved evidence |
| Citation correctness | Source actually supports associated claim |
| Agent task success | Outcome, not just plausible plan |
| Tool and policy accuracy | Correct call, allowed action success, prohibited action rejection |

For text-to-SQL, evaluate execution accuracy plus test-suite accuracy on varied database instances, schema linking and ambiguity handling. Exact SQL strings are insufficient because equivalent queries differ. Use read-only credentials, AST validation, single-statement constraints, tenant restrictions, row/time budgets and audit. A model-generated SQL statement never executes simply because it parses.

## 6. Practice and references

Build a synthetic corpus of specifications, logs and conflicting revisions; include inaccessible documents and indirect prompt injection. Compare retrieval ablations, then add typed tools and a deny-first policy layer. See the [project lab](AI-PROJECT-LAB.md).

[HNSW paper](https://arxiv.org/abs/1603.09320) · [Sentence Transformers](https://www.sbert.net/) · [LangGraph](https://github.com/langchain-ai/langgraph) · [Model Context Protocol](https://modelcontextprotocol.io/) · [NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) · [OWASP GenAI Security](https://genai.owasp.org/)
