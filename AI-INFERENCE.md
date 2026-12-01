---
layout: default
title: LLM Inference and Distributed Serving
track: AI engineering · infrastructure
permalink: /AI-INFERENCE.html
---
# LLM Inference and Distributed Serving

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Next: retrieval and agents](AI-RAG-AGENTS.md)

Design GPU inference systems around latency, memory, throughput, quality and workload isolation instead of a single tokens-per-second benchmark.

## 1. Prefill and decode

```mermaid
sequenceDiagram
    participant U as Client
    participant Q as Gateway / queue
    participant R as Retrieval
    participant G as GPU model
    U->>Q: Request + identity
    Q->>R: Authorized context
    R-->>Q: Evidence
    Q->>G: Prompt tokens
    Note over G: Prefill builds KV state
    G-->>U: First token (TTFT)
    loop Autoregressive decode
        Note over G: Read/update KV, sample token
        G-->>U: Next token
    end
    G-->>U: End of stream
```

TTFT is request-to-first-token; TPOT is (last-token time − first-token time)/(output tokens − 1) for outputs longer than one token. Prefill often compute-intensive, decode often memory-bandwidth-bound at small batches. Profile the actual workload; prefix hits, batching and hardware change the picture. Report p50/p95/p99, error rate and SLO goodput (successful requests meeting requirements per unit time).

## 2. Capacity and GPU memory

Weight memory ≈ parameters × bits/8, excluding metadata and buffers. An 8B 4-bit model is about 4 GB decimal before overhead. KV cache bytes ≈ 2 × layers × KV heads × head dimension × bytes/element × tokens × concurrent sequences. For 32 layers, 8 KV heads, 128 dimensions, FP16 and 8192 tokens, KV ≈1 GiB per sequence; four sequences ≈4 GiB. Shared prefixes and sliding windows can change the allocation.

**Q: Serve 100 engineers.** Estimate arrival rate rather than user count. At 2 requests/s, 1000 input and 150 output tokens, demand is 2000 input and 300 output tok/s. If a measured replica delivers 180 output tok/s at the same mixed workload and SLO, three replicas at 70% planned utilization support 378 output tok/s. Check prefill and VRAM separately and size for failover; if a replica is lost two replicas at the same headroom support only 252 tok/s. Four replicas are needed for this illustrative N+1 budget. Little's Law L=λW helps estimate concurrency when stable.

## 3. Optimization choices

| Technique | Benefit | Trade-off / test |
| --- | --- | --- |
| GGUF Q4/Q5/Q8 | Weight footprint and bandwidth | Accuracy, kernel support, real tok/s |
| GPU offload | Faster compute and less transfer | Fit weights, KV and workspace |
| FlashAttention | Reduced attention memory traffic | Backend and GPU support |
| KV quantization / GQA | More cache capacity | Quality, precision and architecture |
| Prefix caching | Reuse compatible exact prefix | Tenant isolation, eviction |
| Continuous batching | Higher utilization | Tail latency and fairness |
| Paged KV | Less fragmentation | Management overhead |
| Chunked prefill | Short requests less blocked | Tune chunk/batch size |
| Speculative decoding | Potentially faster decode | Acceptance and draft overhead |
| Tensor parallel | Fit large models | Interconnect and collectives |
| Prefill/decode disaggregation | Independent scaling | KV transfer and orchestration |

| Runtime | Choose for | Validate |
| --- | --- | --- |
| llama.cpp | GGUF, local CPU/Metal/CUDA, tuning | Backend flags and GPU offload |
| Ollama | Local model lifecycle and API | Parallel slots, context, runtime limits |
| vLLM | GPU throughput-oriented serving | Model support, cache and SLO |
| SGLang | Structured generation and prefix reuse | Workload-specific scheduling |
| TensorRT-LLM | NVIDIA-specific optimized inference | Engine compatibility, compilation and deployment |
| Ray Serve / Kubernetes | Routing and replica lifecycle | Engine is separate from orchestration |

Features vary with installed versions; check the official documentation before tuning.

## 4. Intelligent model router

```mermaid
flowchart TD
    U["Request + trusted identity"] --> S{"Sensitivity / capability gate"}
    S -->|No eligible model| X["Safe refusal or clarification"]
    S -->|Eligible pool| C{"Complexity classifier"}
    C -->|Deterministic| D["Typed function"]
    C -->|Simple| M["Small local model"]
    C -->|Complex| L["Larger eligible model"]
    D --> V{"Evidence / schema verifier"}
    M --> V
    L --> V
    V -->|Pass| A["Answer"]
    V -->|Fail, within budget| E["Escalate within eligible pool"]
    E --> L
    V -->|Budget exhausted| X
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    classDef denied fill:#fde8e8,stroke:#bb5555,color:#142640;
    class U input;
    class D,M,L,E,A service;
    class S,C,V policy;
    class X denied;
```

**Q: How classify complexity?** Use task type, ambiguity, expected context, required tools/hops, retrieval quality, small-model validation and deadline. Calibrate using actual small/large success labels. Policy precedes routing; escalation cannot expand data permissions. Never interpret reasoning effort as a larger attention-head count. Measure false-easy rate, quality/cost frontier, p95 and escalation rate. At illustrative costs 80% × $0.001 + 20% × $0.01 = $0.0028/request before escalation, 72% below all-large. For local inference estimate GPU time, power and utilization instead of API price.

## 5. Scheduling and overload

Separate gateway model choice, quota and authentication from the engine's token scheduler. Admission controls enforce tokens, concurrency and deadlines. Short/long queues, weighted fair scheduling, cache-aware routing within tenant boundaries, autoscaling and backpressure help control head-of-line blocking. In hot retrieval partitions replicate hot read-only shards, repartition by tenant/size and invalidate ACL-aware caches; do not trade security for hit rate.

**Q: p99 doubles after increasing batch size.** Compare fixed arrival-rate replay, TTFT and TPOT separately, queue depth, cache pressure, context distribution, GPU residency, timeouts and percentiles by model. Roll back if the SLO fails; sweep concurrency and chunking with fixed prompts and quality checks. Do not add component percentiles as if they represented total latency.

## 6. Practical optimization lab

```bash
# On trusted host; verify installed flags first.
ollama pull qwen3:4b
ollama run qwen3:4b
llama-bench -m /path/to/model.gguf -p 512 -n 128 -ngl 99
llama-server -m /path/to/model.gguf -ngl 99 -c 8192 -np 2
```

Record hardware, driver, versions, model digest, quantization, context, output length, cache state, offered load and concurrency. Sweep Q4/Q5/Q8 and 1/2/4 slots. Separate cold and warm tests. Measure actual per-slot context and memory; flags may change. For Ollama test supported `OLLAMA_NUM_PARALLEL`, `OLLAMA_FLASH_ATTENTION` and `OLLAMA_KV_CACHE_TYPE` after baseline. Measure real HTTP streaming TTFT, TPOT, VRAM, throughput, quality and SLO goodput. A hundred samples is an initial p95 check; collect substantially more for stable p99.

## References

[llama.cpp](https://github.com/ggml-org/llama.cpp) · [Ollama FAQ](https://github.com/ollama/ollama/blob/main/docs/faq.mdx) · [vLLM docs](https://docs.vllm.ai/) · [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) · [SGLang](https://github.com/sgl-project/sglang)
