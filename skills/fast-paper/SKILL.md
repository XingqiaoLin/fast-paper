---
name: fast-paper
description: >-
  Rapidly turns minimal engineering tricks, ablations, or empirical ideas into
  top-tier AI paper pitches using two-stage track selection and "biased induction"
  (anchoring simple mechanisms to strong human/cognitive intuitions). Use when the
  user wants fast research ideation, narrative framing, method naming, overview
  figure design, or minimum viable ablation planning across Embodied AI
  (VLA/WAM/RUA), LLM Agents, Multimodal/CV, AI4Science, or ML Systems.
---

# Fast Paper: Biased Induction Engine (快科研 · 偏置归纳)

Traditional multi-agent research frameworks fail velocity because they install a
paranoid Reviewer #2 and compliance auditor in your head *before* you have a
sharp story. **Fast Paper** flips the order: spend 95% of the energy on **Biased
Induction** (projecting a tiny, clean engineering delta onto an unmistakable
human intuition), and save the reviewer check for the last 60 seconds.

## Core Mindset & Integrity Guardrail

1. **No Premature Defensiveness**: Never start by saying "this is incremental",
   "lacks theoretical guarantees", or "needs 10 more baselines".
2. **Simplicity Is Leverage**: Adding just a memory buffer, a conditioning token,
   a frame/token filter, or a retry loop is a *strength*—frame it as
   *non-intrusive, architecture-agnostic, zero-detector overhead*.
3. **Truthful Mechanism, Ambitious Framing**: Never fabricate numbers, metrics,
   citations, or code behavior. Keep the *actual mechanism* 100% honest while
   maximizing the *conceptual altitude* of why that mechanism matters.

---

## Workflow

### Step 1: Two-Stage Track Selection (先选大类，再选子类)

Read [tracks.md](./references/tracks.md) to get the current taxonomy.

- **Stage 1 — Pick Macro-Track (先定大类)**:
  If the user has NOT already named a track or concrete method family, present ONLY
  the **6 Macro-Tracks** (1. Embodied AI & Robotics, 2. LLM Reasoning & Agents,
  3. Multimodal & CV, 4. AI4Science, 5. Core ML & Inference Systems, 6. Custom)
  as a crisp numbered menu (use an interactive question tool if available, or a
  compact numbered list) and wait for their choice.
- **Stage 2 — Pick Sub-Track (大类里挑细分)**:
  Once the Macro-Track is chosen (or inferred from the prompt), present ONLY the
  sub-tracks inside that Macro-Track—for example, inside **Embodied AI**, let the
  user pick **VLA**, **WAM**, **RUA**, or **Manipulation & Sim2Real RL**—alongside
  each sub-track's **1-line Paradigm Blind Spot** so the user sees what reviewers
  currently hate about baselines.
- **Fast-Path Bypass**: If the user's opening prompt already pins both Macro and
  Sub-track (e.g., *"我在做 WAM 的推理加速"*), confirm the selection in one line
  and move straight to Step 2.

### Step 2: Extract the Naked Atomic Trick (剥离土味改动)

Ask the user for (or extract from their prompt/repo diff) two raw sentences:
1. **Atomic Delta (最小实际改动)**: What actually changed in code/data/inference?
   (e.g., *"cached failed rollouts, sliced the error window, conditioned inference on `v=1.0`"*)
2. **Real Win (真实收益)**: What concrete failure mode or cost did it improve?

If the user has no idea yet and wants brainstorming *from scratch* inside their
chosen sub-track, generate **3 low-cost Atomic Deltas** tailored to that
sub-track's blind spot (consult [domain_angles.md](./references/domain_angles.md))
and let them pick one.

### Step 3: Run Biased Induction (偏置归纳 — 碰瓷人类直觉)

Consult [intuition_motifs.md](./references/intuition_motifs.md),
[naming_and_judo.md](./references/naming_and_judo.md), and the selected
sub-track section in [domain_angles.md](./references/domain_angles.md).

Generate **3 distinct Inductive Anchors** from different metaphor families
(e.g., *Cognitive/Pedagogical*, *Physical/Geometric Manifold*,
*Biological/Control Reflex*), then recommend the sharpest one. Each anchor MUST
contain:

1. **Human Intuition Anchor (人类直觉锚点)**: One crisp sentence starting with
   *"Humans don't ..., instead they ..."* (or *"就像人类不会..., 而是..."*).
2. **Baseline Pathology (给 Baseline 诊断一种认知绝症)**: Do not describe
   baseline weakness neutrally; name its structural blind spot (e.g.,
   *open-loop amnesia*, *success-only myopia*, *stateless sandbox blindness*,
   *perceptual over-simulation*).
3. **Taxonomy Lift (三段式学术命名)**: Convert the plain trick into 2–3
   clean module acronyms using `[Qualifier] + [Cognitive/Geometric Noun] + [Action]`.
4. **Weakness Judo (劣势反杀)**: Flip the single most obvious "too simple"
   criticism into an intentional design principle (e.g., *"no extra fault
   detector needed; zero modification to the underlying VLA backbone"*).

Pause only if the choice between anchors depends on user taste; if the user
asked for an end-to-end pitch, lock the strongest anchor and proceed to Step 4.

### Step 4: Output the 1-Page Pitch Card (不写废话，只出杀招)

Deliver one high-density markdown card containing ONLY:

1. **3 Title Candidates**:
   - 1 punchy question/metaphor hook (e.g., *"Can Robots Learn from Mistakes? ..."*)
   - 2 crisp mechanism titles (`Acronym: [Principle]-Driven [Task]`)
2. **4-Sentence Abstract Blueprint** (in target venue English, plus 1-line Chinese
   TL;DR):
   - **S1 (Unspoken Assumption)**: What existing paradigms assume.
   - **S2 (Structural Pathology)**: Why they collapse in real deployment.
   - **S3 (Biased Induction + Simple Hook)**: *"Inspired by [Human Intuition], we propose [Method], which [simple atomic delta]..."*
   - **S4 (Outcome + Plug-and-Play Flex)**: Observed/target gains + zero-overhead property.
3. **Figure 1 / Overview Diagram Spec**:
   - **Left Box**: Data / Failure / Problem Engine.
   - **Middle Box**: Existing frozen/standard backbone + **1 highlighted tiny hook** + **1 intuitive conceptual manifold/trajectory visual** (the "aha!" image).
   - **Right Box**: Closed-loop test-time inference / recovery cycle.
4. **Minimum Viable Evidence (MVE — 最小实验闭环)**:
   - **1 Smoking-Gun Diagnostic Plot**: The single qualitative or toy diagnostic
     that visually proves the intuition exists.
   - **3+1 Minimal Ablation Table**:
     1. Full Method
     2. `w/o Core Hook` (proves the intuition-bearing change works)
     3. `w/o Framing Variant` (proves the specific design isn't redundant)
     4. `Naive Data/Compute Control` (proves gains aren't merely from extra
        data, retries, or tokens)

### Step 5: 60-Second Reviewer #2 Whetstone (仅在结尾加一道保险丝)

End with exactly TWO lines of adversarial polish—never earlier:
- **Fatal Question**: The sharpest *"Isn't this just [trivial trick X]?"* a
  cynical reviewer will throw.
- **Judo Counter + Control**: The 1-sentence factual response and the 1
  targeted ablation/diagnostic row that neutralizes it without bloating scope.
