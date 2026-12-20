# Domain-Specific Biased Induction Playbook (各赛道专属直觉杀器)

Consult ONLY the section matching the user's chosen sub-track in **Step 2–5**.

---

## 1. Embodied AI & Robotics

### 1A. VLA (Vision-Language-Action)
- **Favorite Human Intuitions**: *Muscle memory + deliberate recovery (知错能改)*, *error notebook (错题本)*, *tactile reflex vs. semantic intent*, *proprioceptive grounding*.
- **High-Yield Simple Deltas**:
  - Failure-slice resets + progress conditioning token (recovery without extra fault detector).
  - Episodic failure/success memory bank retrieved by visual embedding similarity.
  - Action-chunk consistency / entropy gating to trigger slow VLM re-query only on slip.
- **Smoking-Gun Diagnostic Plot**: 2D/3D latent manifold trajectory showing a perturbed rollout initially drifting into a red "failure basin" and bending smoothly back into the green "success manifold" once the hook activates.
- **Fatal Reviewer #2 Objection**: *"Isn't this just DAgger / naive negative-data filtering / prompt engineering?"*
  - *Counter + Control*: Show `Naive Failure SFT` fails or collapses (learns bad actions!), whereas your progress/slice/conditioning anchor turns negative trajectories into directional recovery gradients.

### 1B. WAM (World Action Models)
- **Favorite Human Intuitions**: *Mental simulation economy (大脑不会逐像素 4K 渲染物理)*, *affordance-centric imagination*, *predictive error surprise*, *fast motor execution backed by sparse causal foresight*.
- **High-Yield Simple Deltas**:
  - Caching or skipping video-diffusion latent frames during quasi-static motion segments.
  - Masking background pixels / weighting future latent loss strictly on robot-object contact regions.
  - Decoupling video-imagination cadence (low Hz) from action-chunk execution cadence (high Hz) via a tiny conditioning bridge.
- **Smoking-Gun Diagnostic Plot**: Latency vs. Success Pareto curve + attention/gradient heatmap proving compute concentrates on end-effector/object interaction rather than static background walls.
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard diffusion feature caching / TeaCache / lowering FPS?"*
  - *Counter + Control*: Compare against `Uniform Step Skipping / Fixed Stride Cache`; show physical contact transitions collapse under uniform skipping while your contact/surprise-gated trigger preserves physics.

### 1C. RUA (Robot-Use Agents / Code-as-Policy)
- **Favorite Human Intuitions**: *Apprentice engineer with a lab notebook (把机器人当真实物理工作台而非纯代码沙盒)*, *closed-loop sanity checks before committing hardware torque*, *procedural skill consolidation from past crashes*.
- **High-Yield Simple Deltas**:
  - Persistent ROS 2 failure-signature memory (mapping API/sensor failure traces to repaired code patterns).
  - Pre-execution dry-run / kinematics sanity verifier before hardware actuation.
  - Adaptive observation budget (compressing redundant camera/topic logs into state-change diffs).
- **Smoking-Gun Diagnostic Plot**: Step-by-step execution trace showing naive RUA looping blindly on a collision/timeout error vs. RUA + episodic skill memory self-patching on attempt 2, plus normalized compute/latency fairness audit.
- **Fatal Reviewer #2 Objection**: *"Isn't this just Reflexion / standard coding-agent retry on ROS 2?"*
  - *Counter + Control*: Compare against `Unconstrained Text Reflexion`; show physical embodiment breaks pure text reflection (state drift + hardware irreversibility) unless grounded by physical state-diff / safety-invariant checks.

### 1D. Manipulation & Sim2Real RL
- **Favorite Human Intuitions**: *Blindfolded tactile adaptation*, *domain-invariant motor primitives*, *controlled micro-perturbation inoculation*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard domain randomization / residual RL?"*
  - *Counter + Control*: Compare against equal-budget `Uniform Domain Randomization`.

---

## 2. LLM Reasoning, Agents & Post-Training

### 2A. Agentic Workflows & Computer-Use
- **Favorite Human Intuitions**: *Procedural vs. episodic memory*, *working-memory scratchpad hygiene*, *apprentice-to-expert skill crystallization*.
- **High-Yield Simple Deltas**: Distilling successful/failed tool traces into compact reusable state-action rules; dynamic context pruning based on trajectory phase; lightweight rollback checkpoints before destructive tool calls.
- **Smoking-Gun Plot**: Token consumption vs. horizon length curve showing flat/sublinear context growth without accuracy decay.
- **Fatal Reviewer #2 Objection**: *"Isn't this just RAG over past trajectories / standard Reflexion?"*
  - *Counter + Control*: `Raw Trajectory RAG` row (proving raw trace injection bloats context and degrades accuracy compared to distilled/gated memory).

### 2B. Test-Time Scaling & RLVR Reasoning
- **Favorite Human Intuitions**: *Cognitive budget allocation (知道什么时候该停笔)*, *System-1 intuition vs. System-2 check*, *recognizing dead-end proof paths early*.
- **Smoking-Gun Plot**: Accuracy vs. Thinking Tokens Pareto frontier across easy/medium/hard splits.
- **Fatal Reviewer #2 Objection**: *"Isn't this just length penalty / early stopping by confidence?"*
  - *Counter + Control*: Compare against `Fixed Token Budget` and `Naive Length Penalty` (showing they amputate genuinely hard problems while your signal selectively trims redundant verification).

### 2C. Memory, RAG & Context Engineering
- **Favorite Human Intuitions**: *Ebbinghaus active forgetting*, *causal vs. coincidental memory*, *gist-first recall*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just BM25 + summary?"* -> Compare against equal-token `FIFO / Summary Baseline`.

### 2D. Alignment, Steering & Efficiency
- **Favorite Human Intuitions**: *Surgical neuromodulation vs. lobotomy*, *activation-space intent compass*, *sparse critical circuit preservation*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard probing/steering vector / magnitude pruning?"* -> Compare against `Random / Uniform Direction` and `SFT Baseline`.

---

## 3. Multimodal & Computer Vision

### 3A. MLLM & Visual Reasoning
- **Favorite Human Intuitions**: *Visual fixation / saccadic eye-movements (人眼先看全局再盯局部细节)*, *mental canvas sketching before answering*.
- **Smoking-Gun Plot**: Crop/attention overlay on hard spatial/chart benchmarks showing failure when forced to rely on language priors vs. recovery upon visual re-fixation.
- **Fatal Reviewer #2 Objection**: *"Isn't this just zoom-in cropping / high-res tiling?"* -> Compare against `Uniform High-Res Grid` under matched visual token budget.

### 3B. Image / Video Diffusion & Flow Matching
- **Favorite Human Intuitions**: *Painter's coarse-to-fine brushstroke economy*, *temporal object permanence*.
- **Smoking-Gun Plot**: FLOPs/step allocation map across spatial regions or timesteps + FVD/VBench consistency comparison.
- **Fatal Reviewer #2 Objection**: *"Isn't this just DeepCache / TaylorSeer / uniform step reduction?"* -> Compare at matched NFE against uniform step reduction.

### 3C. 3D / 4D Spatial & Autonomous Driving
- **Favorite Human Intuitions**: *Mental rotation / allocentric-to-egocentric binding*, *defensive driving counterfactual anticipation*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just multi-view data augmentation?"* -> Show out-of-distribution viewpoint/occlusion split.

---

## 4. AI4Science

### 4A. Molecular Design & Drug Discovery
- **Favorite Human Intuitions**: *Medicinal chemist's SAR (Structure-Activity Relationship) intuition*, *scaffold anchoring with pharmacophore conflict pruning*, *multi-objective Pareto compromise rather than single-metric obsession*.
- **Smoking-Gun Plot**: Chemical space / scaffold diversity vs. multi-property success rate (showing baselines collapse onto high-score unsynthesizable hacks while your hook preserves synthetic accessibility + QED + potency).
- **Fatal Reviewer #2 Objection**: *"Isn't this just reward-weighted filtering / standard multi-objective RL?"*
  - *Counter + Control*: Compare against `Linear Scalarized RL / Rejection Sampling` at equal oracle calls.

### 4B. Protein & Biomolecular Engineering
- **Favorite Human Intuitions**: *Conformational ensemble breathing (蛋白质不是刚体雕塑)*, *co-evolutionary residue dialogue*.
- **Fatal Reviewer #2 Objection**: *"Does this actually beat simple ESM/backbone fine-tuning on held-out clusters?"* -> Enforce sequence-identity cluster split (`<30%` / `<40%` seq ID) in the 3+1 table.

### 4C. Materials, PDE & AI Scientist Loops
- **Favorite Human Intuitions**: *Falsification-first scientific method (波普尔证伪经济性)*, *physical conservation invariant anchoring*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just standard PINN residual loss / random LLM brainstorming?"* -> Show long-horizon energy/mass drift curve or discovery-per-experiment efficiency curve.

---

## 5. Core ML & Inference Systems

### 5A. Inference Systems & Speculative Decoding
- **Favorite Human Intuitions**: *Information-theoretic triage*, *heavy-head vs. light-tail routing*.
- **Smoking-Gun Plot**: Throughput (tok/s) vs. downstream reasoning accuracy (not just perplexity!) under matched VRAM.
- **Fatal Reviewer #2 Objection**: *"Isn't this just H2O / StreamingLLM / standard speculative decoding?"* -> Compare at matched KV memory budget or batch size on reasoning benchmarks where naive eviction breaks.

### 5B. Data-Centric, Synthetic Data & Continual Learning
- **Favorite Human Intuitions**: *Epistemic immune system against inbreeding (防止合成数据近亲繁殖退化)*, *difficulty-calibrated curriculum*.
- **Fatal Reviewer #2 Objection**: *"Isn't this just perplexity filtering?"* -> Show multi-generation collapse curve comparing your selection criterion against `Perplexity Filtering` and `Random Mixing`.
