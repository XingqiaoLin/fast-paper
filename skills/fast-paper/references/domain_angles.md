# Domain-Specific Fast-Paper Playbook (全赛道 2026 前沿极简杀招库)

Every candidate below obeys **15-line engineering ceiling × 2025–2026 frontier ×
serious universal intuition × razor-sharp 1-line headline** (`让模型学会 XXX` OR
`基于 XXX 的...`). Keep outputs equally concise.

---

## 1. Embodied AI & Robotics

### 1A. VLA (Vision-Language-Action)
- **让模型学会在动作漂移后自我纠偏** — Collect failed rollout slices and condition test-time inference on constant high-value token `v=1.0`, zero extra fault detector (~20 lines).
- **基于局部回溯重置的 VLA 鲁棒操作** — When gripper slip or visual surprise spikes, rewind action chunking to last stable keyframe anchor and re-sample (~15 lines).
- **Smoking-Gun Plot**: Latent trajectory curve showing perturbed rollout bending back from failure basin into success manifold.
- **Fatal Reviewer #2 Objection**: *"Isn't this just DAgger / naive negative-data filtering?"* -> Control: `Naive Failure SFT` (proving raw failure data hurts, while conditioned recovery lifts success).

### 1B. WAM (World Action Models)
- **让模型学会只推演关键接触瞬间** — Cache static video-world latent frames during free-space approach and trigger full denoising strictly during object contact (~20 lines).
- **基于物理状态差分的 WAM 推理加速** — Skip redundant future video-frame prediction when predicted latent state-delta falls below threshold (~15 lines).
- **Smoking-Gun Plot**: Control frequency (Hz) vs. Task Success Pareto frontier + compute allocation concentrated on contact frames.
- **Fatal Reviewer #2 Objection**: *"Isn't this just uniform step skipping or TeaCache?"* -> Control: `Uniform Stride Caching` at matched FLOPs (showing contact tasks fail under uniform skipping).

### 1C. RUA (Robot-Use Agents / Code-as-Policy)
- **让模型学会记住物理执行教训** — Store ROS 2 hardware failure signatures and repaired control patches in a lightweight JSON/embedding memory retrieved before new scripts (~20 lines).
- **基于物理边界预检的具身代码智能体** — Insert a 10-line kinematics/workspace-bounds dry-run verifier before dispatching agent-written robot commands (~15 lines).
- **Smoking-Gun Plot**: Closed-loop recovery rate over sequential tasks + normalized execution budget audit.
- **Fatal Reviewer #2 Objection**: *"Isn't this just Reflexion on ROS 2?"* -> Control: `Pure Text Reflexion` (showing ungrounded text reflection loops fail on physical state/hardware drift).

### 1D. Manipulation & Sim2Real RL
- **基于隐空间微扰不变性的灵巧操作迁移** — Add tiny tactile/visual feature perturbation consistency during lightweight adaptation without massive domain randomization (~20 lines).
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard Domain Randomization?"* -> Control: `Equal-Budget Uniform DR`.

---

## 2. LLM Reasoning, Agents & Post-Training

### 2A. Agentic Workflows & Computer-Use
- **让模型学会沉淀可执行避坑规则** — Distill repeated multi-step tool failures into compact conditional guard rules instead of appending raw trajectory logs (~20 lines).
- **基于状态差分压缩的长程智能体控制** — Replace full DOM/terminal history with minimal state-change diffs across steps (~15 lines).
- **Smoking-Gun Plot**: Context token usage vs. horizon length staying flat without accuracy drop.
- **Fatal Reviewer #2 Objection**: *"Isn't this just trajectory RAG / Reflexion?"* -> Control: `Raw Trajectory RAG` (proving raw trace injection bloats context and adds noise).

### 2B. Test-Time Scaling & RLVR Reasoning
- **让模型学会在恰当时刻终止冗余推理** — Monitor step-level entropy/answer stability during CoT and halt generation upon early convergence (~15 lines).
- **基于关键分叉回溯的推理预算分配** — Branch/resample only at high-entropy reasoning tokens while greedily decoding routine steps (~20 lines).
- **Smoking-Gun Plot**: Accuracy vs. Thinking Tokens Pareto curve across easy/hard difficulty bins.
- **Fatal Reviewer #2 Objection**: *"Isn't this just fixed length truncation / naive confidence early-exit?"* -> Control: `Fixed Token Budget` & `Naive Length Penalty`.

### 2C. Memory, RAG & Context Engineering
- **让模型学会主动遗忘低效历史记忆** — Decay and evict stored memory items based on downstream retrieval utility rather than recency alone (~15 lines).
- **Fatal Reviewer #2 Objection**: *"Isn't this just LRU / FIFO + summary?"* -> Control: `Equal-Capacity FIFO / Summary`.

### 2D. Alignment, Steering & Efficiency
- **基于激活空间差分引导的零训练对齐** — Compute layer activation difference on a small contrastive pair set and inject `h + α·v` via forward hook (~15 lines).
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard steering vectors / prompting?"* -> Control: `Few-Shot System Prompt` & `Random Direction`.

---

## 3. Multimodal & Computer Vision

### 3A. MLLM & Visual Reasoning
- **让模型学会先定位细节再做视觉推理** — Trigger high-resolution local crop re-inspection solely on high-entropy visual regions while keeping global context coarse (~20 lines).
- **基于背景对照扣减的视觉幻觉抑制** — Subtract logits computed on a masked/blank-image baseline at inference to cancel pure language-prior guessing (~15 lines).
- **Smoking-Gun Plot**: Attention/crop map + hallucination rate vs. visual token budget.
- **Fatal Reviewer #2 Objection**: *"Isn't this just VCD / uniform high-res tiling?"* -> Control: `Uniform Tiling / Standard VCD` at matched visual token count.

### 3B. Image / Video Diffusion & Flow Matching
- **基于时序静态缓存的流匹配视频加速** — Reuse previous-step latent features in low-motion spatial patches while full-computing dynamic regions (~15 lines).
- **让模型学会在生成中段纠偏构图** — When mid-step cross-attention alignment drifts, add minimal noise back a few steps and re-steer (~15 lines).
- **Smoking-Gun Plot**: Compute FLOPs heatmap over frames + VBench/FVD at matched NFE.
- **Fatal Reviewer #2 Objection**: *"Isn't this just TeaCache / uniform step reduction?"* -> Control: `Equal-NFE Uniform Step Reduction`.

### 3C. 3D / 4D Spatial & Autonomous Driving
- **基于关键风险瞬间的端到端驾驶重聚焦** — Keep sparse temporal tokens in routine cruising and trigger dense multi-view re-computation only under occlusion/interaction spikes (~20 lines).
- **Fatal Reviewer #2 Objection**: *"Isn't this just keyframe subsampling?"* -> Control: `Fixed-Rate Keyframe Sampling` on long-tail corner-case splits.

---

## 4. AI4Science

### 4A. Molecular Design & Drug Discovery
- **让模型学会避开不可合成高分死角** — Keep a small negative memory of high-score but unsynthesizable generated scaffolds and apply lightweight repulsion during decoding (~20 lines).
- **基于多目标折中流形的分子先导优化** — Steer generation along balanced Pareto improvement vectors instead of scalarized single-metric gradients (~15 lines).
- **Smoking-Gun Plot**: Multi-property success vs. synthetic accessibility / scaffold diversity (showing baselines collapse onto metric-hacked junk).
- **Fatal Reviewer #2 Objection**: *"Isn't this just reward-weighted filtering / scalarized RL?"* -> Control: `Equal-Oracle Rejection Sampling / Linear Scalarized RL`.

### 4B. Protein & Biomolecular Engineering
- **让模型学会途中自我纠偏** — During Boltz/AF3 co-folding diffusion, detect mid-trajectory steric clashes or confidence drops and backtrack a few steps (~15 lines).
- **基于背景对比引导的蛋白结合体设计** — Run ESM3/Boltz inference alongside an unrelated decoy protein and subtract decoy activations/logits to suppress promiscuous high-score traps (~15 lines).
- **让模型学会区分真稳态与脆弱幻觉** — Apply tiny coordinate perturbation to high-score predicted complexes and rerun final steps to test equilibrium snap-back (~10 lines).
- **Smoking-Gun Plot**: Clash/RMSD recovery trajectory or decoy-separated specificity distribution across `<30%` sequence-identity held-out clusters.
- **Fatal Reviewer #2 Objection**: *"Isn't this just running multiple random seeds or naïve filtering?"* -> Control: `Equal-NFE Multi-Seed Best-of-N` on `<30%` seq-ID splits.

### 4C. Materials, PDE & AI Scientist Loops
- **基于物理守恒投影的长程 PDE 稳定推演** — Every N rollout steps, project neural-operator predictions back onto exact conservation invariants with zero retraining (~15 lines).
- **让模型学会优先证伪高风险科学假设** — Rank candidate AI-scientist experiments by expected falsification per lab-cost rather than raw novelty score (~20 lines).
- **Smoking-Gun Plot**: Long-horizon mass/energy conservation drift curve or discovery hit rate per experimental budget.
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard PINN residual loss / random LLM ideation?"* -> Control: `Post-hoc Smoothing` / `Unconstrained Hypothesis Search` at equal oracle calls.

---

## 5. Core ML, Representation & Systems

### 5A. Inference Systems & Speculative Decoding
- **基于未来贡献度的自适应 KV 缓存保留** — Evict KV entries by downstream token uncertainty/entropy impact rather than raw cumulative attention magnitude (~20 lines).
- **Smoking-Gun Plot**: Throughput (tok/s) vs. long-context reasoning accuracy (beyond perplexity) at matched VRAM.
- **Fatal Reviewer #2 Objection**: *"Isn't this just H2O / StreamingLLM?"* -> Control: `H2O / Sliding Window` at identical KV budget on multi-step reasoning tasks.

### 5B. Data-Centric, Synthetic Data & Continual Learning
- **基于跨模型分歧的高价值合成数据筛选** — Select synthetic training samples by disagreement between target and reference checkpoints rather than raw perplexity (~15 lines).
- **Smoking-Gun Plot**: Multi-generation performance curve showing baselines collapsing while selective mixing stays stable.
- **Fatal Reviewer #2 Objection**: *"Isn't this just perplexity filtering?"* -> Control: `Perplexity Filtering` & `Random Mixing` at equal token count.
