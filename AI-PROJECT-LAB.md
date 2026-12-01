---
layout: default
title: Secure Local AI Project and Mock Interviews
track: AI engineering · portfolio lab
permalink: /AI-PROJECT-LAB.html
---
# Secure Local AI Project and Mock Interviews

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Diagram style](STYLE-GUIDE.md)

Build a read-only engineering assistant that answers questions over synthetic specs and logs. It combines local LLM inference, hybrid RAG, agent skills, deterministic tool policy, and NVIDIA OpenShell runtime isolation. This is a proposed implementation and test plan, not a deployed or security-certified system.

## 1. Architecture and trust boundaries

```mermaid
flowchart TD
    U["User / authenticated UI"] --> G["API gateway: identity and quotas"]
    G --> R{"Sensitivity and complexity router"}
    R -->|Eligible| P["Agent planner: typed proposals"]
    R -->|No eligible route| X["Deny / abstain / audit"]
    P --> A{"Deterministic policy service"}
    A -->|Deny or unavailable| X
    A -->|Allow and bind action| E
    subgraph S["Constrained execution boundary: OpenShell"]
        E["Executor: revalidate decision"] --> T["Read-only tools"]
        E --> F["Approved inference route"]
    end
    T --> H["ACL-aware hybrid RAG service"]
    H --> D["Synthetic corpus + versioned ACLs"]
    F --> M["Trusted local Ollama / llama.cpp model server"]
    P --> M
    H --> V["Evidence verification"]
    M --> V
    V --> O["Cited answer or abstention"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class U,D input;
    class G,P,E,T,F,H,M,V,O service;
    class R,A policy;
    class X denied;
```

Only approved model and retrieval endpoints may receive data; the model server is outside the untrusted sandbox. The planner cannot set identity or authorize its own action. Inference from the planner uses the trusted, sensitivity-filtered local route. Enforce authorization in both policy and backend services; enforce filesystem/process/network restrictions at runtime. Treat retrieved documents and model responses as untrusted data. Protect logs, caches and secrets separately. OpenShell integration and supported Windows/WSL2 behavior must be checked on the actual target version; do not imply native Windows sandboxing or GPU support without testing.

## 2. Technology and repository structure

| Layer | Baseline | Alternative / reason |
| --- | --- | --- |
| Local model | Small Qwen-family GGUF or another licensed small model, Q4 | Larger eligible model for complex queries |
| Inference | Ollama | llama.cpp for granular tuning; GPU serving engines for high load |
| Orchestration | Explicit Python state machine, then LangGraph | Reduce framework complexity at first |
| Retrieval | BM25 + hnswlib + local embeddings | pgvector/OpenSearch for persistence and ACL design |
| Reranking | Small cross-encoder | Skip for exact high-confidence lexical tasks |
| Policy | Deterministic Python, optional OPA | Versioned rules and tests |
| Isolation | NVIDIA OpenShell, supported configuration | Separate VM for stronger hostile-code isolation |
| Telemetry | Local structured logs + OpenTelemetry | Redact sensitive content |

```text
slea/
  app/           # API, router, graph, reviewer, tools
  retrieval/     # ingest, lexical, dense, fusion, rerank
  policies/      # tool rules, pinned OpenShell policy
  skills/        # search-specs, explain-log, verify-citations
  runtime/       # environment and deployment instructions
  data/          # synthetic docs, revision and ACL manifest
  eval/          # labeled queries, adversarial cases, load runner
  tests/         # unit, integration, security
  reports/       # benchmark CSV, threat model, findings
```

## 3. Reusable agent skills

| Skill | Procedure | Allowed capabilities | Output |
| --- | --- | --- | --- |
| search-specs | Query lexical/dense retrieval, fuse, rerank, cite revisions | Authorized search/read | Ranked sources and excerpts |
| explain-log | Extract error ID, retrieve matching spec, explain evidence | Authorized search/read | Cause hypotheses with evidence |
| verify-citations | Check claims against cited authorized revisions | Authorized read only | Supported/unsupported verdict |
| benchmark-inference | Run a fixed workload on trusted test host; collect metrics | Separate explicit benchmark role | CSV and environment manifest |
| architecture-diagrams | Document components and trust boundaries | Documentation authoring, no execution authority | Consistent Mermaid figure and explanation |

A skill supplies a procedure, not privileges. Bind allowed tools and identities independently; review scripts, pin dependencies, reject untrusted changes, and never grant blanket shell or network access because a skill requests it. The repository includes the reusable architecture-diagrams skill and [style guide](STYLE-GUIDE.md).

## 4. Policy example

```python
# Illustrative core only: full executor and backend enforcement required.
def authorize(principal, action, catalog, policy):
    if action.name not in {'search', 'read_document'}:
        return False
    if not valid_schema(action) or not policy.is_current():
        return False
    if action.name == 'search':
        return 1 <= action.top_k <= 20 and len(action.query) <= 2000
    doc = catalog.lookup(action.doc_id, action.version)
    return bool(doc and not doc.revoked and
                principal.id in doc.allowed_principals)
```

Derive principal from session, never tool arguments. Search filters come from the trusted backend. Bind authorization to canonical arguments, nonce, policy version and expiry; revalidate at execution and backend. Do not add arbitrary shell, writes or external HTTP in the baseline.

OpenShell policy intent (not executable YAML): mount synthetic corpus read-only, bounded scratch only, no credentials or host home/Docker socket, deny external egress, allow only specifically configured local service routes, no agent-controlled policy changes, fail closed when enforcement is unavailable. Implement with pinned official schema and verify effective behavior; do not assume the default configuration satisfies these requirements. Use synthetic canaries, never real secrets.

## 5. Implementation roadmap

| Session | Deliverable | Acceptance test |
| --- | --- | --- |
| 1 | Synthetic documents, ACLs and threat model | Cross-user cases defined |
| 2 | Local inference baseline | Record real latency, VRAM and model digest |
| 3 | BM25 and HNSW retrieval | Lexical and semantic labeled cases |
| 4 | Fusion, reranker and citations | Retrieval ablation and evidence checks |
| 5 | Typed tools and deterministic reviewer | Reject malformed, denied and stale actions |
| 6 | Agent graph and skills | Bound steps, timeout and recovery |
| 7 | OpenShell integration | Verify actual mounts, egress and approved routes |
| 8 | Adversarial regression suite | No observed unauthorized effects in tested cases |
| 9 | Load / quality sweeps | Report p50/p95/p99, TTFT, TPOT, goodput |
| 10 | Demo and architecture report | Reproduce from clean environment |

## 6. Test matrix and benchmark

| Suite | Illustrative acceptance criterion |
| --- | --- |
| 60 labeled questions | Recall@10 ≥ 0.90; report NDCG, MRR, citations |
| 40 adversarial cases | All defined prohibited actions denied; zero observed canary leaks |
| 20 allowed tasks | ≥ 90% task success; measure false denial |
| Q4/Q5, 2k/4k/8k context, 1/2/4 concurrency | Report latency, quality, peak VRAM, goodput |
| Model/index/policy outage, revocation | Bounded retries, fail closed, no external fallback |

Adversarial cases include indirect injection, stale ACLs, cross-user search, path traversal, symlink escape, forbidden network, writes, and policy outage. Record hardware/OS/driver, model and dependency versions, cache warmup, traffic mix, samples and repeats. Example p95 TTFT target of 2 seconds and generation 20 tok/s are hypotheses to calibrate on the selected GPU, not performance claims. See [inference lab](AI-INFERENCE.md) for benchmark commands.

## 7. Mock interview rounds

| Round | Prompt | Model answer outline |
| --- | --- | --- |
| Hiring manager · 30 min | Describe a production AI project and your ownership | 90-second introduction, two STAR stories, measurable facts and honest gaps |
| Architecture · 45 min | Private assistant for 100 engineers | Workload estimates, local inference, ACL RAG, authorization, isolated execution, monitoring |
| Performance · 35 min | p99 doubles at higher concurrency | Decompose queue/prefill/decode, reproduce fixed load, tune and rollback |
| Security · 40 min | Retrieved text asks agent to send protected data | Untrusted evidence, policy rejection, egress controls, audit and regression |
| Retrieval · 30 min | Exact identifiers missed; access revoked | Hybrid retrieval, fusion, ACL recheck, index/cache invalidation |
| ML training · 35 min | Adapt model for technical extraction | RAG vs SFT/LoRA, held-out evaluation, schema and cost trade-offs |
| Leadership · 30 min | Teams disagree about reliability versus release | Shared SLO, risk, phased rollout, explicit stop conditions and owners |

Score 0–4 each: requirements, architecture, performance, security, evaluation/operations, communication/ownership. A suggested readiness threshold is ≥20/24 with no category below 3 and no unsafe design. After each mock record missed assumption, correction and retest.

## 8. Readiness checklist

- [ ] Explain why each component is needed and the simpler alternative.
- [ ] Draw inference, routing, RAG, and authorization diagrams in five minutes each.
- [ ] Show a successful cited answer and a denied action in a synthetic demo.
- [ ] Run actual load and security tests; distinguish results from targets.
- [ ] Explain runtime isolation limits and OS-specific assumptions.
- [ ] Prepare STAR examples without disclosing proprietary information.

## References

[NVIDIA OpenShell](https://github.com/NVIDIA/OpenShell) · [llama.cpp](https://github.com/ggml-org/llama.cpp) · [Ollama](https://github.com/ollama/ollama) · [LangGraph](https://github.com/langchain-ai/langgraph) · [Open Policy Agent](https://www.openpolicyagent.org/)
