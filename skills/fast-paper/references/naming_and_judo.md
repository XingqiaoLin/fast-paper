# Naming Dictionary, Weakness Judo & Pitch Templates

Use this reference in **Step 3** and **Step 4**. Keep every output serious,
publishable, and crisp—never bloated.

---

## 1. Plain Engineering -> Serious Academic Phrasing

Apply `[Temporal / Structural Qualifier] + [Cognitive / Geometric Noun] + [Action]`:

| ~15-Line Engineering Delta | Serious Academic Phrasing |
| :--- | :--- |
| backtrack & re-run a few diffusion steps | confidence-triggered mid-trajectory backtracking |
| subtract decoy/background logits | background-contrastive specificity steering |
| shake coordinates & rerun last steps | perturbation-resilient equilibrium probing |
| store failed cases in JSON/list | failure-driven episodic experience consolidation |
| slice last N steps before error | localized horizon-bounded credit assignment |
| feed constant `v=1.0` at test time | constant high-value conditioning / manifold steering |
| skip static frames via cache | surprise-gated temporal feature caching |
| check bounds before running robot script | pre-commit physical invariant verification |
| forward hook activation addition | non-intrusive test-time activation steering |
| truncate CoT when stable | convergence-gated reasoning termination |
| didn't retrain the foundation model | training-free, architecture-agnostic, zero-intrusion |

---

## 2. Weakness Judo Table (劣势反杀话术)

Never apologize for a 15-line change. Flip simplicity into deliberate rigor:

| Reviewer #2 Attack | Defensive Mistake (AVOID) | Serious Judo Counter (USE THIS) |
| :--- | :--- | :--- |
| *"You only added a small cache / hook / scalar."* | *"Our change is modest and we plan larger architectures later..."* | *"Non-intrusiveness is the core design principle: we unlock recovery/specificity with zero backbone retraining or auxiliary detector overhead."* |
| *"You skipped steps / reused features."* | *"Caching approximates full inference with slight error..."* | *"Full computation across quasi-static transitions reflects perceptual redundancy; gating concentrates compute on high-uncertainty state changes."* |
| *"It's just subtracting a decoy / perturbation test."* | *"This heuristic works well empirically..."* | *"Differential calibration against background baselines directly operationalizes specificity, while perturbation probing separates true attractor basins from brittle artifacts."* |
| *"No convergence proof."* | *"We leave theory to future work..."* | *"Diagnostic trajectory and equal-budget control ablations directly isolate the causal mechanism."* |

---

## 3. Pitch Card Micro-Templates

### Candidate Line Rule (二选一，越短越锋利)
Every brainstormed direction MUST use ONE of these two single-line headers:
- **A**: `让模型学会 [核心直觉能力]`
- **B**: `基于 [极简新机制] 的 [当前赛道任务]`
Follow with 1 plain sentence stating the ~15-line change.

### 4-Sentence Abstract Formula
1. **S1 (Assumption)**: `[Model family] achieve strong performance via [standard paradigm], implicitly assuming [fragile assumption].`
2. **S2 (Pathology)**: `In practice, however, this assumption induces [Pathology Name], causing [concrete failure mode].`
3. **S3 (Intuition + Hook)**: `Inspired by [serious cognitive/physical principle], we propose **[ACRONYM]**, a [training-free / non-intrusive] mechanism that [honest ~15-line delta].`
4. **S4 (Outcome)**: `Across [target benchmarks], [ACRONYM] improves [metric] while requiring [zero retraining / minimal overhead].`

### 3+1 Minimum Viable Ablation Table
1. **Full (`ACRONYM`)** — Complete proposed loop
2. **`w/o [Core Intuition Hook]`** — Removes the named principle
3. **`w/o [Trigger / Conditioning]`** — Removes the selective gate/steering trigger (proves not blind)
4. **`Equal-Budget Naive Control`** — e.g., `Equal-NFE Best-of-N` / `Naive Failure SFT` / `Uniform Stride Cache` / `Pure Text Reflexion` (kills *"you just spent more data or compute!"*)
