# Domain-Specific Fast-Paper Playbook (全赛道 2026 轻量前沿杀招库)

Candidates mix **lightweight post-training (LoRA / SFT / DPO / GRPO / Value
Tokens / Small Adapters)** and **inference hooks** (1–3 days of realistic work,
no from-scratch pretraining). Pair with live papers from `scripts/fetch_openreview.py`.

---

## 1. Embodied AI & Robotics

### 1A. VLA (Vision-Language-Action)
- **让模型学会在动作漂移后自我纠偏** — Build a failure-recovery slice data engine, add a progress-aware value token, and lightly fine-tune VLA so constant `v=1.0` at inference steers recovery.
- **基于局部失败回退微调的 VLA 鲁棒操作** — Collect slip-to-recovery sub-trajectories and run lightweight LoRA conditioning to rewind unstable action chunks.
- **Control to beat**: `Naive Failure SFT` (proving raw failure data hurts without recovery alignment).

### 1B. WAM (World Action Models)
- **让模型学会只推演关键接触瞬间** — Add a lightweight contact-surprise gate + LoRA adapter so video-action diffusion caches static approach frames and allocates full steps to contact.
- **基于潜在物理状态对齐的世界动作模型加速** — Fine-tune a small temporal bridge projecting sparse video foresight directly into high-frequency action chunks.
- **Control to beat**: `Uniform Stride Caching` at matched control frequency.

### 1C. RUA (Robot-Use Agents / Code-as-Policy)
- **让模型学会记住物理执行教训** — Maintain a failure-signature memory of ROS 2 hardware faults and lightly fine-tune / condition planner selection on repaired action patterns.
- **基于物理边界预检的具身代码智能体** — Pair coding-agent planning with a lightweight learned or kinematic pre-execution feasibility check before robot actuation.
- **Control to beat**: `Pure Text Reflexion` (showing ungrounded text retries fail under physical drift).

### 1D. Manipulation & Sim2Real RL
- **基于触觉扰动一致性微调的灵巧操作迁移** — Add lightweight feature-perturbation consistency adaptation on top of pretrained visuomotor policies without full domain randomization retraining.
- **Control to beat**: `Equal-Budget Uniform Domain Randomization`.

---

## 2. LLM Reasoning, Agents & Post-Training

### 2A. Agentic Workflows & Computer-Use
- **让模型学会沉淀可执行避坑规则** — Distill repeated tool failures into compact structured rules and run lightweight SFT/DPO so agents respect invariants without dumping long logs.
- **基于状态差分微调的长程智能体控制** — Train a lightweight LoRA policy over DOM/terminal state-change diffs rather than full raw trajectory histories.
- **Control to beat**: `Raw Trajectory RAG / Reflexion`.

### 2B. Test-Time Scaling & RLVR Reasoning
- **让模型学会在恰当时刻终止冗余推理** — Fine-tune with length-calibrated GRPO/RLVR conditioned on step convergence so easy tasks halt early without hurting hard problems.
- **基于关键分叉回溯的推理预算分配** — Use a small process-value head to branch/resample solely at high-entropy reasoning pivots.
- **Control to beat**: `Fixed Token Budget` & `Naive Length Penalty`.

### 2C. Memory, RAG & Context Engineering
- **让模型学会主动遗忘低效历史记忆** — Train a lightweight utility scorer via outcome feedback to prune stale context entries rather than relying on FIFO/recency.
- **Control to beat**: `Equal-Capacity FIFO / Summary`.

### 2D. Alignment, Steering & Efficiency
- **基于对比方向条件微调的零侵入对齐** — Combine contrastive activation extraction with a tiny rank-4 LoRA steering adapter to stabilize refusal/helpfulness trade-offs.
- **Control to beat**: `Standard Prompting` & `Full-Layer SFT`.

---

## 3. Multimodal & Computer Vision

### 3A. MLLM & Visual Reasoning
- **让模型学会先定位细节再做视觉推理** — Use lightweight RLVR/SFT to train a crop-then-answer policy that zooms into high-uncertainty regions under a fixed visual token budget.
- **基于对照去先验微调的视觉幻觉抑制** — Run lightweight contrastive preference tuning pairing real visual grounding against language-prior hallucinations.
- **Control to beat**: `Uniform High-Res Tiling` at matched visual tokens.

### 3B. Image / Video Diffusion & Flow Matching
- **基于运动显著性蒸馏的流匹配视频加速** — Distill/fine-tune a lightweight temporal router that skips redundant static patches while preserving dynamic motion flow.
- **让模型学会在生成中段纠偏构图** — Fine-tune a mid-step spatial consistency condition token that triggers bounded backtracking when object layout drifts.
- **Control to beat**: `Equal-NFE Uniform Step Reduction / TeaCache`.

### 3C. 3D / 4D Spatial & Autonomous Driving
- **基于风险瞬间的端到端驾驶重聚焦** — Train a lightweight safety-salience gate inside driving VLAs to allocate dense multi-view tokens strictly during occlusion/interaction spikes.
- **Control to beat**: `Fixed-Rate Keyframe Sampling` on corner-case splits.

---

## 4. AI4Science

### 4A. Molecular Design & Drug Discovery
- **让模型学会从“合成失败与低活性分子”中反向纠偏** — Construct recovery trajectories from high-docking/unsynthesizable failures to valid edits and lightly SFT/LoRA condition generation.
- **基于脱靶对比偏好对齐的高选择性分子设计** — Build `(target-selective vs. promiscuous high-score)` preference pairs and run lightweight DPO on 3D pocket or Mol-LLM generators.
- **让模型学会“只改关键基团”的克制型先导优化** — Train Mol-LLM with edit-distance-penalized GRPO over Matched Molecular Pairs (MMPs).
- **Control to beat**: `Equal-Oracle Rejection Sampling` & `Linear Scalarized RL`.

### 4B. Protein & Biomolecular Engineering
- **让模型学会途中自我纠偏** — Train a small clash/confidence progress signal on Boltz/AF3 diffusion trajectories to trigger mid-trajectory backtracking and recovery.
- **基于脱靶对比对齐的蛋白结合体特异性设计** — Fine-tune ESM3/binder generators with lightweight contrastive DPO against promiscuous decoy complexes.
- **让模型学会在构象微扰下保持稳定结合** — Fine-tune final co-folding/design layers with small coordinate-perturbation consistency on `<30%` seq-ID splits.
- **Control to beat**: `Equal-NFE Multi-Seed Best-of-N` on `<30%` sequence-identity splits.

### 4C. Materials, PDE & AI Scientist Loops
- **基于守恒律正则微调的长程 PDE 神经算子推演** — Add a lightweight conservation-invariant projection + short-rollout fine-tuning step to eliminate multi-step drift.
- **让模型学会优先证伪高风险科学假设** — Train an AI-scientist planner via outcome-weighted preference tuning to rank experiments by falsification value per lab cost.
- **Control to beat**: `Post-hoc Smoothing` / `Unconstrained Hypothesis Search` at equal oracle calls.

---

## 5. Core ML, Representation & Systems

### 5A. Inference Systems & Speculative Decoding
- **基于语义贡献预测的自适应 KV 缓存保留** — Train a tiny 2-layer head predicting future token entropy contribution to guide KV eviction beyond raw attention sums.
- **Control to beat**: `H2O / StreamingLLM` at identical KV VRAM budget on reasoning tasks.

### 5B. Data-Centric, Synthetic Data & Continual Learning
- **基于跨代分歧校准的高价值合成数据筛选** — Train a lightweight reference-disagreement scorer to curate synthetic loops without recursive collapse.
- **Control to beat**: `Perplexity Filtering` & `Random Mixing` at equal token count.
