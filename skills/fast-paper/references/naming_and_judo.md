# Naming Dictionary, Weakness Judo & Pitch Templates

Use this reference in **Step 4** and **Step 5**. Keep every output serious,
publishable, and crisp—never bloated.

---

## 1. Lightweight Mechanism -> Serious Academic Phrasing

Apply `[Temporal / Structural Qualifier] + [Cognitive / Geometric Noun] + [Action]`:

| Lightweight Mechanism | Serious Academic Phrasing |
| :--- | :--- |
| failure-to-recovery slice + LoRA / value token | progress-aware recovery conditioning / failure-driven policy refinement |
| contrastive DPO / logit subtraction vs. decoy | background-contrastive specificity alignment |
| edit-penalized GRPO on MMP pairs | minimal-intervention constrained optimization |
| mid-step backtrack on clash / low confidence | confidence-triggered mid-trajectory backtracking |
| micro-perturbation consistency fine-tuning | perturbation-resilient equilibrium stabilization |
| adaptive caching / routing adapter | salience-gated temporal feature reuse |
| pre-commit invariant check / projection | invariant-constrained execution verification |
| convergence-calibrated RLVR early stop | convergence-gated deliberation budgeting |

---

## 2. Weakness Judo Table (劣势反杀话术)

Never apologize for building on top of an existing foundation model rather than pretraining from scratch:

| Reviewer #2 Attack | Defensive Mistake (AVOID) | Serious Judo Counter (USE THIS) |
| :--- | :--- | :--- |
| *"You only used LoRA / DPO / a small conditioning token."* | *"Our modification is modest and we leave architecture redesign to future work..."* | *"Non-intrusive post-training is a core virtue: we unlock missing behavior while preserving pretrained capability with minimal compute."* |
| *"Isn't this just training on extra negative data?"* | *"We acknowledge using more failure samples..."* | *"Rather than discarding costly failed rollouts or negative molecules, we convert existing failure signal into structured recovery/contrastive supervision."* |
| *"No closed-form convergence proof."* | *"We plan theoretical analysis later..."* | *"Equal-budget controls (`Naive Failure SFT`, `Equal-NFE Best-of-N`) plus diagnostic trajectory plots directly isolate the causal mechanism."* |

---

## 3. Pitch Card Micro-Templates

### Candidate Line Rule (二选一，越短越锋利)
Every brainstormed direction MUST use ONE of these two single-line headers:
- **A**: `让模型学会 [核心直觉能力]`
- **B**: `基于 [极简新机制] 的 [当前赛道任务]`
Follow with 1 plain sentence stating the concrete lightweight training or inference work.

### 4-Sentence Abstract Formula
1. **S1 (Assumption)**: `[Model family] achieve strong performance via [standard paradigm], implicitly assuming [fragile assumption].`
2. **S2 (Pathology)**: `In practice, however, this assumption induces [Pathology Name], causing [concrete failure mode].`
3. **S3 (Intuition + Mechanism)**: `Inspired by [serious cognitive/physical principle], we propose **[ACRONYM]**, a [lightweight post-training / non-intrusive] framework that [honest mechanism].`
4. **S4 (Outcome)**: `Across [target benchmarks], [ACRONYM] improves [metric] while preserving [backbone efficiency / zero retraining overhead].`

### 3+1 Minimum Viable Ablation Table
1. **Full (`ACRONYM`)** — Complete proposed loop
2. **`w/o [Core Intuition Hook]`** — Removes the named mechanism
3. **`w/o [Steering / Reward / Trigger]`** — Removes selective conditioning/gating
4. **`Equal-Budget Naive Control`** — e.g., `Equal-NFE Best-of-N` / `Naive Failure SFT` / `Standard DPO/RL` / `Uniform Cache` (kills *"you just spent more data or LoRA compute!"*)
