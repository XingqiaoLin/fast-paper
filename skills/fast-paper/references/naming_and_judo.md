# Naming Dictionary, Weakness Judo & Pitch Templates

Use this reference in **Step 3** and **Step 4**.

---

## 1. Plain Engineering -> Top-Tier Taxonomy Dictionary

Apply the 3-piece naming formula: **`[Temporal / Structural Qualifier]` + `[Cognitive / Geometric Noun]` + `[Mechanism Action]`**

| Plain Engineering Phrase | Upgraded Academic Phrasing |
| :--- | :--- |
| save failed examples | failure-trajectory mining / negative-episode harvesting |
| slice the last N steps | localized trajectory slicing / horizon-bounded credit assignment |
| fixed token `v=1.0` at test time | constant high-value conditioning / test-time goal-manifold steering |
| replay buffer / cache | non-parametric episodic memory / experience consolidation bank |
| cosine similarity lookup | latent-space associative recall / semantic neighborhood retrieval |
| drop low-attention tokens | salience-guided token compaction / redundancy-pruned representation |
| skip diffusion / video steps | temporal feature persistence / predictive latent caching |
| retry when error occurs | closed-loop drift recovery / bounded self-repair execution |
| weighted loss by step | progress-aware dense alignment / temporal credit calibration |
| prompt template + check | structured cognitive scaffolding / self-verifying execution harness |
| didn't modify model weights | training-free, architecture-agnostic, zero-intrusion adaptation |
| simple heuristic threshold | lightweight structural prior / uncertainty-calibrated trigger |

---

## 2. Weakness Judo Table (劣势反杀话术)

Never apologize for simplicity. Flip every likely Reviewer #2 complaint into a design principle:

| Obvious Weakness | Defensive Mistake (DON'T DO) | Judo Counter-Frame (DO THIS) |
| :--- | :--- | :--- |
| *"You only added a small cache / prompt / token."* | *"Although our change is modest, we plan to explore larger architectures in future work..."* | *"Crucially, **non-intrusiveness is the core design principle**: we unlock recovery without modifying the underlying backbone or adding brittle external detectors."* |
| *"You just trained on failed trajectories you already collected."* | *"We acknowledge this uses slightly more data than pure success SFT..."* | *"Rather than discarding costly failed rollouts as waste, we **repurpose free negative supervision** already generated during standard deployment."* |
| *"You only skipped inference steps with a cache."* | *"Our caching approximates the full forward pass with minor error..."* | *"Full computation at every step reflects **perceptual waste**; exploiting physical temporal continuity concentrates compute exclusively on dynamic transitions."* |
| *"It's just a constant / scalar conditioning trick."* | *"Fixing `v=1.0` is an empirical heuristic that works well in our tests..."* | *"Constant high-value conditioning acts as an **explicit manifold attractor**, steering drifting rollouts back toward high-progress states."* |
| *"No convergence proof / purely empirical."* | *"We leave theoretical analysis to future work..."* | *"Our diagnostic trajectory analysis directly verifies the causal mechanism—showing latent alignment shifting smoothly from failure basins back to the success manifold."* |

---

## 3. Pitch Card Micro-Templates

### 4-Sentence Abstract Formula
1. **Sentence 1 (Unspoken Assumption)**: `[Field/Model class] achieve impressive generalization by [standard paradigm], implicitly assuming [fragile assumption, e.g., error-free open-loop execution / uniform compute].`
2. **Sentence 2 (Structural Pathology)**: `In real-world deployment, however, this assumption induces [Pathology Name]—causing models to [dramatic failure mode, e.g., freeze or spiral irreversibly after minor physical drift].`
3. **Sentence 3 (Intuition + Simple Hook)**: `Inspired by [Human Intuition], we propose **[ACRONYM]**, a [non-intrusive / plug-and-play] framework that [exact honest atomic delta in elevated taxonomy].`
4. **Sentence 4 (Evidence + Flex)**: `Across [benchmarks/settings], [ACRONYM] improves [target metric] by [+X% / reduces cost by Yx] while requiring [zero backbone modification / minimal overhead].`

### 3+1 Minimum Viable Ablation Table
| Variant | What It Tests | Why You Need It |
| :--- | :--- | :--- |
| **Full (`ACRONYM`)** | Complete proposed loop | Anchor row |
| **`w/o [Core Intuition Hook]`** | Remove the named mechanism (e.g., no progress weighting or no failure reset) | Proves the conceptual component matters |
| **`w/o [Steering / Conditioning]`** | Keep data/memory, remove the test-time steering/gating trigger | Proves test-time mechanism isn't redundant |
| **`Naive Control` (+1 killer row)** | e.g., Naive SFT on failed data / Random cache / Extra retry budget | Kills *"you just gave it more data / retries!"* |
