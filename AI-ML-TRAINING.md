---
layout: default
title: ML, Deep Learning and Training
track: AI engineering · foundations
permalink: /AI-ML-TRAINING.html
---
# ML, Deep Learning and Training

[Home](README.md) · [Interview playbook](AI-SYSTEMS-INTERVIEW-PLAYBOOK.md) · [Next: inference](AI-INFERENCE.md)

Build the mathematical and systems vocabulary needed to explain model choices, optimize training, and diagnose generalization failures.

## 1. Machine learning fundamentals

| Concept | Meaning | Interview trap |
| --- | --- | --- |
| Bias and variance | Underfitting versus sensitivity to training sample | More capacity is not always better |
| L1 / L2 | Sparsity versus weight shrinkage | Regularization is not a substitute for proper splits |
| Cross entropy | Negative log probability of correct class | Accuracy hides calibration and imbalance |
| MSE / MAE / Huber | Squared, absolute and robust regression losses | Choose loss based on error cost |
| Precision / recall | Positive prediction correctness / actual positive coverage | Optimize threshold using validation data |
| PR-AUC / ROC-AUC | Ranking metrics; PR more informative for rare positives | PR-AUC depends on prevalence |
| Calibration | Predicted probabilities match observed frequencies | Evaluate reliability curves and Brier score |

**Q: Design a defect classifier with only 0.2% positives.** Start with time- or group-aware splits to prevent leakage, logistic/gradient-boosting baselines, precision-recall curves and recall at acceptable false-positive rate. Use class weights or sampling only on training data. Calibrate on held-out natural prevalence, choose threshold from business costs, monitor false negatives by product and time. Accuracy of 99.8% can be worthless.

**Q: How would you diagnose overfitting?** Compare train/validation learning curves, inspect split leakage and distribution shift, try regularization, augmentation and early stopping, measure repeated-seed variability and use an untouched test set. If both losses are poor, inspect optimization, labels, features and capacity first.

## 2. Neural network architectures

| Architecture | Best fit | Main trade-off |
| --- | --- | --- |
| MLP | Tabular or dense features | Limited structural inductive bias |
| CNN | Local spatial patterns | Long-range interaction needs depth |
| LSTM/GRU | Sequential signals, small recurrent tasks | Sequential training and limited long-context efficiency |
| Transformer | Language, vision, multimodal, sequence policies | Attention and memory costs |
| Graph neural network | Relationships, topology, circuits | Oversmoothing and sampling scalability |
| Mixture of experts | Sparse compute at large parameter count | Routing balance, all-to-all communication, expert memory |

```mermaid
flowchart LR
    T["Tokens"] --> E["Embeddings + position"] --> A["Causal self-attention"] --> M["MLP + residual / norm"] --> O["Vocabulary logits"]
    O --> L["Next-token loss"]
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    class T,E input;
    class A,M,O service;
    class L policy;
```

A decoder-only transformer repeats attention and MLP blocks; residual and normalization ordering depends on architecture. Training predicts next tokens with a causal mask; inference samples or selects one token at a time.

**Q: Explain self-attention.** Project hidden states into Q, K and V; compute softmax(QKᵀ/√d) V with causal masking. Multiple heads learn different interactions. Full attention has quadratic sequence-length work for attention scores; FlashAttention reduces memory traffic without changing exact attention mathematically (up to numerical differences). GQA shares fewer K/V heads, reducing KV cache. RoPE encodes relative position through rotations; extending context requires quality evaluation.

**Q: Encoder vs decoder vs encoder-decoder?** Encoders use bidirectional context and are suited for embeddings/classification; causal decoders generate text; encoder-decoder architectures condition generation on encoded source inputs. Choose according to task, latency and available models.

## 3. Optimization and training

Gradient descent updates parameters using loss derivatives. AdamW maintains first/second moment estimates and decoupled weight decay. Mixed precision uses FP16/BF16 with appropriate accumulation; FP16 may require loss scaling. Gradient accumulation simulates a larger effective batch, but changes optimizer step frequency; clip gradients if needed. Warmup and decay stabilize large-model training. Track training/validation loss, gradient norm, learning rate, throughput, memory and data quality.

**Q: How much training memory?** Count parameters, gradients, optimizer states, activations and workspaces. A common BF16 Adam configuration can require roughly 16 bytes/parameter for weights, gradients, FP32 master weights and two FP32 moments before activations, but implementations vary. 7B × 16 bytes ≈112 GB decimal; shard state, checkpoint activations or use PEFT rather than assuming a single GPU fits.

## 4. Model adaptation and alignment

| Method | Use when | Limitation |
| --- | --- | --- |
| RAG | Facts change or need citations | Retrieval quality and access control |
| Prompt / few-shot | Task small or rapidly evolving | Context cost and instability |
| SFT | Need stable behavior or format | Label quality, forgetting |
| LoRA / QLoRA | Limited trainable parameters / memory | Base model capability and adapter management |
| DPO | Offline preference pairs available | Preference bias and distribution coverage |
| RLHF | Learn from reward model and online policy optimization | Cost, reward hacking and instability |
| RL with verifiable rewards | Objective checks exist, e.g. tests or math | Exploiting incomplete reward and narrow transfer |
| GRPO-style optimization | Group-relative reward baseline for sampled completions | Sampling cost, reward quality, variance |

```mermaid
flowchart TD
    B["Base model"] --> S["Supervised fine-tuning"]
    S --> P["Preference / verifiable reward optimization"]
    P --> E{"Quality and safety evaluation"}
    E -->|Pass| D["Versioned deployment"]
    E -->|Fail| R["Improve data or objective"]
    R --> S
    classDef input fill:#eaf1fd,stroke:#5576a3,color:#142640;
    classDef service fill:#e4f5ef,stroke:#40836c,color:#142640;
    classDef policy fill:#fff2d8,stroke:#b7791f,color:#142640;
    class B input;
    class S,P,D,R service;
    class E policy;
```

**Q: What does LoRA do?** Replace full dense updates with low-rank delta BA, where rank r is much smaller than matrix dimensions. Freeze base weights; train adapters; optionally merge when compatible. QLoRA quantizes frozen base weights to save memory while training adapters. Evaluate against prompt/RAG baseline; measure catastrophic forgetting and task slices.

## 5. Distributed training

| Strategy | Shards | Bottleneck |
| --- | --- | --- |
| Data parallel | Batches across full replicas | Gradient all-reduce |
| FSDP/ZeRO | Parameters, gradients, optimizer states depending on stage | All-gather and reduce-scatter |
| Tensor parallel | Matrix operations across GPUs | Frequent collectives, interconnect |
| Pipeline parallel | Model layers across stages | Fill/drain bubbles and imbalance |
| Expert parallel | Experts across devices | Token routing and all-to-all |

**Q: How do you reduce pipeline bubbles?** Increase microbatches, balance stage compute, overlap transfers and consider interleaved schedules. For P balanced stages and M microbatches, idealized fill/drain bubble fraction is (P−1)/(M+P−1); P=4, M=12 gives 20%. More microbatches affect activations, memory and overhead. Profile real collective and compute timelines; use checkpointing and restartable data loading.

## 6. Practice

- Train logistic regression and a small tree model on a rare-event synthetic dataset; compare PR-AUC, calibration and threshold cost.
- Fine-tune a small open model with LoRA on synthetic structured outputs; compare held-out schema validity against prompt-only baseline.
- Explain how you would scale the same experiment to 8 GPUs and recover after a worker failure.

## References

[PyTorch tutorials](https://pytorch.org/tutorials/) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [LoRA](https://arxiv.org/abs/2106.09685) · [DPO](https://arxiv.org/abs/2305.18290) · [FlashAttention](https://arxiv.org/abs/2205.14135)
