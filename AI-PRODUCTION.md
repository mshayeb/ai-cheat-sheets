---
layout: default
title: Production AI, Safety and Evaluation
track: AI engineering · production
permalink: /AI-PRODUCTION.html
---
# Production AI, Safety and Evaluation

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Next: project lab](AI-PROJECT-LAB.md)

Design reliable machine learning platforms, deploy models under measurable quality and safety gates, and debug incidents across the data and inference stack.

## 1. Data and feature platforms

```mermaid
flowchart LR
    S["Event / batch sources"] --> V["Schema and quality checks"] --> O["Versioned offline store"]
    O --> T["Point-in-time training set"] --> M["Train and register model"]
    O --> F["Materialized online features"]
    M --> I["Serving endpoint"]
    F --> I
    I --> E["Monitoring and feedback"]
    E --> V
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    class S,O,F input;
    class T,M,I,E service;
    class V policy;
```

A feature serving platform combines historical point-in-time features for training and fresh low-latency features for serving, with definitions, lineage and access control. Feast is an open-source feature store; Tecton and Hopsworks are broader platform alternatives. Offline storage may use Iceberg or Delta; online features may use Redis, Cassandra or DynamoDB. Spark supports batch and streaming workloads; Flink targets stateful streaming; Ray supports distributed Python workloads. Choose consistency, freshness, cost and operational burden by task. Prevent future-data leakage and train-serving skew with versioned transformations and temporal joins.

**Q: How design an embedding service?** Separate ingestion from query traffic, batch embeddings, pin model/tokenizer and normalized dimension, version indexes, support backfill and blue/green index migration, validate retrieval before switching, and carry ACLs through every cache and result. Size CPU/GPU from measured QPS, batch and latency, not the embedding model name.

## 2. Multimodal and edge deployment

| Workload | Baseline | Deployment concern |
| --- | --- | --- |
| Audio classification | Log-mel features + small CNN or audio transformer | Windowing, noise, microphone variation |
| Vision | CNN/ViT classifier or detector | Resolution, preprocessing, accelerator operators |
| Vision-language | Image encoder + projection + language model | Image token budget and hallucinated details |
| Robotics | Behavior cloning / ACT action chunks | Closed-loop safety, covariate shift, real-time latency |
| Time series | Seasonal naive, SARIMA, gradient boosting | Rolling-origin split, seasonality, hierarchy |
| Forecast foundation model | Pretrained time-series model | Zero/few-shot performance versus local baseline |

**Q: Deploy a bird-call classifier on a phone.** Use labeled audio, group split by recording session/location to prevent leakage, augment background noise and evaluate macro-F1, false positives and battery/latency. Compare log-mel CNN with compact transformer. Quantize and export using platform-supported tooling, test real devices and unknown species abstention. Do not use the test data for threshold selection.

**Q: Design on-device transformer inference.** Establish target TTFT, sustained decode speed, peak memory and energy per task; profile CPU/GPU/NPU operator coverage, dynamic shapes, memory transfers and thermal throttling. Use smaller architecture, distillation, quantization, static shapes when appropriate and context limits. Compare quality and hardware-specific runtimes (e.g., Core ML or TensorRT for supported targets). For robotics isolate hard real-time controller from probabilistic language planning, enforce motion limits and safe stop independently.

## 3. Evaluation architecture

```mermaid
flowchart TD
    D["Versioned dataset and slices"] --> B["Baseline + candidate"]
    B --> Q["Task and retrieval evaluation"]
    B --> P["Performance and resource tests"]
    B --> S["Safety and adversarial tests"]
    Q --> G{"Release gates"}
    P --> G
    S --> G
    G -->|Pass| C["Canary deployment"]
    G -->|Fail| X["Block and investigate"]
    C --> M["Monitor and compare"]
    M -->|Regression| X
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class D input;
    class B,Q,P,S,C,M service;
    class G policy;
    class X denied;
```

**Q: How evaluate LLMs in CI?** Define task-specific labels and representative historical, adversarial and fresh cases. Use deterministic checks when possible, calibrated model judges when needed, and human adjudication on disputed or high-impact cases. Compare paired outcomes; report confidence intervals and slice regressions, not just means. Version model, tokenizer, prompt, retrieval, tools, policies and dataset. Block critical safety failures; canary quality and SLO changes before broad rollout. Never claim that passing a finite suite proves safety.

| Dimension | Example gate (illustrative) |
| --- | --- |
| Task quality | No material regression on labeled critical slices |
| Retrieval | Recall@10 ≥ 0.90 on synthetic benchmark |
| Grounding | Cite supported evidence or abstain |
| Security | Zero observed unauthorized actions in defined tests |
| Performance | p95 TTFT ≤ agreed SLO at fixed arrival rate |
| Reliability | Known failures recover within bounded retries |
| Cost | Track cost or GPU-seconds per successful task |

## 4. AI safety and secure operations

AI safety includes robustness, harmful or unreliable outputs, alignment failures, misuse, privacy, and safe actions. Technical controls include threat modeling, capability-limited tools, deterministic authorization, sandboxing, robust evaluation, red teaming, monitoring, approval and incident response. Alignment techniques (SFT, preference optimization, RLHF and verifiable rewards) change behavior but do not replace system controls. Reward hacking and distribution shift can invalidate apparently successful training. Test for prompt injection from documents and tools, data exfiltration, cross-tenant caches, excessive agency and untrusted supply-chain components.

**Q: How handle a model hallucinating a numeric limit?** Retrieve the versioned source and use deterministic parsing/validation against authoritative values. The model may explain the result, not invent or approve the limit. Reject unsupported claims, cite evidence, ask clarification and provide a human review path.

## 5. MLOps, observability and incidents

Use immutable artifacts, infrastructure-as-code, repeatable experiments, model registry, tests and deployment rollback. OpenTelemetry traces request spans; metrics cover queue depth, errors, TTFT, TPOT, saturation, cache hit rates, GPU memory, retrieval and policy outcomes. Never record raw sensitive prompts by default. Distinguish model degradation, data drift, label drift and infrastructure issues.

**Q: Production AI accuracy suddenly drops.** Check traffic mix and source freshness, compare model/prompt/retriever versions, inspect errors and slices, replay a stable golden dataset, isolate the first bad stage, rollback or route to safe fallback, communicate impact and add regression tests. Use incident timeline, owner, root cause and preventive actions.

## 6. Practice and references

Implement a versioned evaluation runner with separate quality, security, latency and reliability gates. Compare a baseline and candidate on identical held-out examples; report failures and uncertainty. For deployment, use a synthetic canary and rollback plan.

[MLflow](https://mlflow.org/) · [Feast](https://docs.feast.dev/) · [OpenTelemetry](https://opentelemetry.io/) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) · [OWASP GenAI Security](https://genai.owasp.org/)
