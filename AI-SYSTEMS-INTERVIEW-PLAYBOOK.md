---
layout: default
title: AI Systems Interview Playbook
track: AI engineering · senior interview preparation
permalink: /AI-SYSTEMS-INTERVIEW-PLAYBOOK.html
---
# AI Systems Interview Playbook

[Home](README.md) · [ML and training](AI-ML-TRAINING.md) · [Inference](AI-INFERENCE.md) · [RAG and agents](AI-RAG-AGENTS.md) · [Production](AI-PRODUCTION.md) · [Project lab](AI-PROJECT-LAB.md)

A comprehensive study route for ML engineers, applied AI engineers, AI infrastructure engineers and technical leads. Work from mathematical foundations through model training, retrieval, inference, safety, evaluation and production deployment. All example benchmarks and SLOs are illustrative unless explicitly measured. No private resume, employer data or interview transcript is included in this public repository.

## Study map

```mermaid
flowchart TD
    A["ML foundations and transformers"] --> B["Training and alignment"]
    B --> C["Inference and distributed serving"]
    C --> D["Retrieval and agent systems"]
    D --> E["Production, security and evaluation"]
    E --> F["End-to-end portfolio lab"]
    F --> G["Timed mock interviews"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    class A,B input;
    class C,D,E,F service;
    class G policy;
```

Each stage builds on the previous one. Experienced engineers can start at inference or retrieval and fill gaps in training as needed.

| Guide | Skills | Checkpoint |
| --- | --- | --- |
| [ML and training](AI-ML-TRAINING.md) | Statistics, losses, optimization, architecture, fine-tuning, distributed training | Explain attention, LoRA, data leakage and training bottlenecks |
| [Inference and serving](AI-INFERENCE.md) | Prefill/decode, quantization, KV cache, scheduler, routing, GPU profiling | Size replicas and memory; defend latency trade-offs |
| [Retrieval and agents](AI-RAG-AGENTS.md) | BM25, HNSW, reranking, RAG, agents, MCP, skills, security | Draw permission-aware retrieval and policy-gated tools |
| [Production and evaluation](AI-PRODUCTION.md) | MLOps, multimodal, data platforms, observability, alignment, security | Design a deployment and test failure modes |
| [Practical project and mocks](AI-PROJECT-LAB.md) | Local LLM, OpenShell, hybrid RAG and deterministic policy | Demonstrate with synthetic data and report results |

## Interview answer structure

Clarify users and constraints; define throughput, availability, quality and security targets; estimate workload; sketch the simplest architecture; compare alternatives; analyze bottlenecks and failures; specify evaluation, monitoring and rollout. For behavior questions use situation, task, action, result and lessons. Separate personal contributions from team outcomes and proposed solutions.

## Advanced system design question bank

| Question | Strong answer outline | Follow-up |
| --- | --- | --- |
| Train a model on imbalanced events | Group/time split, baseline, class weighting, PR-AUC, calibration | Label drift and operating threshold |
| Fine-tune versus retrieve? | RAG for changing facts; SFT for behavior; PEFT for efficiency; evaluate independently | DPO versus RLHF |
| Scale training across 64 GPUs | Choose data/tensor/pipeline parallel after memory budget; overlap collectives; checkpoint | Pipeline bubbles and failure recovery |
| Serve local LLM for 100 engineers | Peak token demand, model residency, batching, admission and p95 SLO | KV cache, replica sizing and failover |
| Route complex queries | Policy first, calibrated classifier, bounded escalation and verifier | False-easy rate and cost per success |
| Search a terabyte corpus | ACL-aware BM25 plus dense HNSW, RRF, rerank, provenance | Revocation and index hot shards |
| Build an autonomous agent | Typed state, deterministic authorization, isolated executor, bounded retries | Injection, duplicate effects and denial |
| Evaluate a text-to-SQL assistant | Execution and test-suite accuracy, schema linking, read-only sandbox | Ambiguity and tenant separation |
| Deploy multimodal/edge AI | Profile preprocessing, compression, supported operators, power budget | Drift, fallback and quantization |
| Investigate latency regression | Trace queue/retrieval/prefill/decode, replay fixed traffic, bisect, canary rollback | p99 sample size and saturation |
| Prevent sensitive information leakage | Data classification, trusted identity, ACL, egress denial, cache/log controls | Revocation races and compromised tools |
| Build feature/embedding platforms | Versioned offline data, online serving, point-in-time joins, monitoring | Train-serving skew and freshness |

## Skill matrix

| Domain | Foundation | Senior-level evidence |
| --- | --- | --- |
| ML | Regression, classification, loss, regularization | Cost-sensitive thresholds, calibration, robust slices |
| Deep learning | PyTorch, CNN, attention, transformers | Distributed training, profiling, memory accounting |
| Generative AI | Tokenization, embeddings, SFT, RAG | Alignment, evaluation and inference architecture |
| Serving | APIs, GPU basics, batching | Capacity math, tail latency, scheduler and failover |
| Agents | Tools, state, skills, MCP | Deterministic policy, approvals, sandbox and reliability |
| Data | SQL, pipelines, feature stores | Lineage, point-in-time correctness and revocation |
| Safety | Injection, privacy, least privilege | Defense in depth and security regression suite |
| Leadership | Communication, code review | Trade-off decisions, incident ownership, adoption |

## Readiness checklist

- [ ] Deliver a 90-second introduction grounded in actual experience.
- [ ] Whiteboard transformer attention, loss functions and model adaptation.
- [ ] Calculate weight/KV memory, replica needs and training parallelism.
- [ ] Explain batching, quantization, scheduling, goodput and tail latency.
- [ ] Draw hybrid RAG and permission checks without notes.
- [ ] Explain agent skills versus tools, MCP and deterministic enforcement.
- [ ] Define offline, online, safety and statistical evaluation gates.
- [ ] Demonstrate a reproducible local project and denied action.
- [ ] Prepare four STAR stories with verifiable evidence and no confidential details.
- [ ] Complete two timed system designs and one hiring-manager mock.

## Review plan

| Day | Focus | Deliverable |
| --- | --- | --- |
| 1 | ML and deep learning | Loss, metrics, transformer and adaptation whiteboard |
| 2 | Training and inference | Memory math and baseline benchmark |
| 3 | Serving and routing | Capacity estimate and SLO trade-offs |
| 4 | RAG and agent orchestration | Retrieval diagram and failure cases |
| 5 | Security and production | Threat model and regression gates |
| 6 | Portfolio project | Synthetic data demo and benchmark report |
| 7 | Mock interviews | Scored rubric, corrections and retest |

## Related guides

Use the existing [Codex](CODEX.md), [Claude Code](CLAUDE-CODE.md) and [Antigravity](ANTIGRAVITY.md) labs to practice tool use and repeatable skills. Follow the [shared style guide](STYLE-GUIDE.md) when adding diagrams or new pages.
