# Anti-Stiffness Intuition Operators (反死板偏置归纳四式)

Linear ML ideation always says: *"Detect bad behavior X -> penalize X."*
Break stiffness by routing mechanisms through these **4 Contrarian Operators**
(keep every explanation serious, natural, and instantly intuitive):

---

## Operator 1: Weaponize the Flaw (缺陷武器化)
*Stop trying to delete the "bug"—ask where that exact tendency is a biological or physical superpower.*
- **Core Move**: Take what baselines suppress (stickiness, noise, forgetting, instability, over-exploration) and turn it into the **headline capability**.
- **Examples**:
  - Protein promiscuous stickiness -> **让模型学会高粘性蛋白设计** (broad-spectrum molecular Velcro / wet bio-adhesive / universal capture probes).
  - LLM hallucinated divergence -> **让模型学会构造反事实科学假设** (deliberately ungrounded hypothesis generation before falsification filtering).
  - Robotic micro-jitter -> **让模型学会用试探性微抖脱困** (tactile wiggling to break contact friction deadlock, like turning a stuck key).
- **Pathology in Baselines**: *Over-Sanitized Myopia* (baselines sanitize away the exact physical/exploratory property needed for the task).

## Operator 2: Broad-First Then Prune (先放后收 / 两阶段进化)
*Stop demanding step-zero perfection—imitate biological evolution by saturating first and sculpting second.*
- **Core Move**: Split a hard, near-zero-hit task into **Stage 1 (greedy/sticky/loose capture)** + **Stage 2 (minimal local pruning)**.
- **Examples**:
  - Protein Binder -> **让模型学会“先粘住再变专一”的进化式结合** (mimicking immune affinity maturation: high-stickiness attachment first, minimal residue pruning second).
  - Small Molecule -> **让模型学会先搭粗骨架再剪枝成药** (anchor pocket binding first, trim synthetic liabilities second).
  - Reasoning -> **让模型学会先发散试错再提炼短直觉** (broad exploratory rollouts distilled into short crisp traces).
- **Pathology in Baselines**: *Premature Perfection Collapse* (demanding strict selectivity at step 0 yields near-zero hits on hard targets).

## Operator 3: Tunable Dial Over Binary Rule (可调旋钮替代死开关)
*Instead of choosing between two conflicting poles (sticky vs. selective, fast vs. accurate), turn the conflict into one continuous conditioning knob.*
- **Core Move**: Add a single scalar/token dial calibrated via lightweight conditioning so one model spans the whole behavioral spectrum.
- **Examples**:
  - Protein -> **基于“可编程粘性旋钮”的蛋白设计** (dial high for multi-target/bio-glue; dial low for ultra-selective drugs).
  - Diffusion / WAM -> **基于“想象保真度旋钮”的世界动作控制** (dial coarse physics gist for fast cruising vs. crisp prediction at contact).
- **Pathology in Baselines**: *Rigid Single-Mode Lock-In*.

## Operator 4: Contrarian Inversion (逆向反直觉)
*Attack the benchmark's unspoken sacred cow—prove that chasing the conventional metric actually harms real utility.*
- **Core Move**: Show that "more confidence / more memory / lower variance" is a trap, and introduce controlled ambiguity, active forgetting, or deliberate perturbation.
- **Examples**:
  - Protein -> **让模型学会保留“适度构象松弛”以兼容动态结合** (over-confident rigid designs snap when targets breathe).
  - Agents / RAG -> **让模型学会主动遗忘陈旧经验** (infinite memory causes toxic retrieval inertia).
  - VLA / Molecules -> **让模型学会从失败与碰撞中反向恢复** (training only on successes causes open-loop collapse).

---

## Classic Mechanism -> Principle Reference
- **Error slice + value token**: Mid-course self-recovery (*Irreversible Error Lock-In*).
- **Perturbation consistency**: Attractor-basin equilibrium vs. fragile artifacts.
- **Residual/local edit**: Surgical local refinement rather than global rewrite.
- **Asymmetric compute/gating**: Perceptual economy on high-surprise transitions.
