---
name: fast-paper
description: >-
  Rapidly turns lightweight engineering or post-training ideas into top-tier AI
  paper pitches using two-stage track selection, mandatory live reading of 10
  recent OpenReview papers across ICLR/ICML/NeurIPS, and "biased induction"
  (anchoring mechanisms to serious, intuitive cognitive/physical principles).
  Use when the user wants fast research ideation, narrative framing, method
  naming, overview figure design, or minimum viable ablation planning across
  Embodied AI (VLA/WAM/RUA), LLM Agents, Multimodal/CV, AI4Science, or Systems.
---

# Fast Paper: Biased Induction Engine (快科研 · 偏置归纳)

Traditional multi-agent research frameworks kill velocity by installing a
paranoid Reviewer #2 in your head before you even have a story. **Fast Paper**
grounds every pitch in **10 real, recent OpenReview papers across the top 3 ML
conferences (ICLR, ICML, NeurIPS)**, then puts 95% of its energy into **Biased
Induction**—elevating a clean, lightweight change into an unmistakable
cognitive or physical paradigm.

## Hard Calibration Rules (铁律)

1. **Lightweight Post-Training & Inference Ceiling (允许轻量训练，不强求 training-free)**:
   Do NOT restrict ideas to toy zero-training hacks. Target **1–3 days of
   lightweight engineering or post-training** on top of existing 2025–2026
   foundation models: e.g., **LoRA / SFT / DPO / GRPO (RLVR) / Value-Conditioned
   Tokens / Small Adapters / Failure-Recovery Data Engines + Inference Hooks**.
   Avoid full backbone pretraining from scratch.
2. **Mandatory OpenReview 3-Conference Calibration (强迫先读三大会 10 篇，但只做风向校准)**:
   Before proposing new ideas or writing a Pitch Card, you MUST fetch and read
   **10 recent OpenReview papers across ICLR, ICML, and NeurIPS** in the user's
   chosen sub-track via [fetch_openreview.py](./scripts/fetch_openreview.py).
   Use them strictly as **background calibration** (to absorb current frontier
   tasks, base models, framing style, and reviewer taste)—**do NOT frame new
   ideas as incremental patches, rewrites, or extensions of a specific retrieved
   paper**. Never fabricate paper titles, ratings, or links from memory.
3. **Serious, Universal Intuition (严肃且一眼懂)**: Intuition anchors must be
   dignified cognitive, scientific, or physical principles worthy of NeurIPS,
   ICML, ICLR, or Nature Computational Science. Forbid both colloquial memes/slang
   and obscure niche textbook jargon.
4. **Razor-Sharp 1-Line Candidates (越短越锋利，直给大白话)**: Present every
   candidate angle as **1 crisp headline** using either format (OR—never force
   both into one sentence):
   - **Format A**: `让模型学会 [核心直觉能力]`
   - **Format B**: `基于 [极简新机制] 的 [当前赛道任务]`
   Followed by **STRICTLY ONE short plain spoken sentence** (~25–35 Chinese
   characters or ~15–20 English words) explaining what actually changes—NO
   multi-clause jargon stacking (e.g., *"把撞歪的失败构象留作恢复样本，加一个条件 Token 轻量微调，让模型偏了能自己拉回来。"*).
5. **Truthful Mechanism, Ambitious Framing**: Never invent metrics, results, or
   code behavior. Save reviewer skepticism strictly for the final step.

---

## Workflow

### Step 1: Two-Stage Track Selection (先选大类，再选子类)

Read [tracks.md](./references/tracks.md).
- **Stage 1 — Pick Macro-Track**: If the user has not named a domain, present
  ONLY the **6 Macro-Tracks** and wait for their choice.
- **Stage 2 — Pick Sub-Track**: Present ONLY the sub-tracks inside that
  Macro-Track (e.g., **VLA / WAM / RUA / Sim2Real** under Embodied AI; **4A Mol
  / 4B Protein / 4C PDE & AI Scientist** under AI4Science) with each sub-track's
  **1-line Paradigm Blind Spot**.
- **Fast-Path Bypass**: If both Macro and Sub-track are already clear, confirm in
  one line and proceed straight to Step 2.

### Step 2: Mandatory OpenReview Read (强迫精读最近三大会 10 篇)

Immediately run the bundled OpenReview reader (pure Python stdlib, no pip
dependencies) for the chosen sub-track:

```bash
python3 ./scripts/fetch_openreview.py --track <SUBTRACK_ID> --total 10 --with-reviews 3
```

*(Use `--query "<keywords>"` if the user gave a specific niche topic or chose `6. Custom`.
If OpenReview API network access is blocked in the current sandbox and cannot be
permitted, fall back to web search across `site:openreview.net` for ICLR, ICML,
and NeurIPS so 10 real recent papers are still read.)*

Read the retrieved titles, venues, abstracts/TL;DRs, and reviewer notes, then
output a compact **OpenReview 10-Paper Meta Pulse (3 bullets + collapsible list)**:
- **What's Actually Winning**: Common frontier tasks, base models, and lightweight deltas in the 10 papers.
- **Winning Narrative Pattern**: How accepted papers elevate simple deltas into serious intuitions.
- **Live Reviewer Traps**: Recurring objections from the retrieved OpenReview reviews.
- **10 Papers Read**: Put the numbered list (`Title` + `Venue` + `OpenReview URL` + 1-line essence) inside a compact collapsible `<details>` block. Use this pulse strictly to calibrate frontier context and taste—never to write "Paper X++" patches.

### Step 3: Lock or Brainstorm Standalone Lightweight Angles (独立脑暴，不改写现有论文)

- If the user **already brought a trick/diff**: Distill their **Lightweight Delta**
  and **Real Win** in 2 plain lines, then run Biased Induction in Step 4.
- If the user **needs ideas**: Consult [domain_angles.md](./references/domain_angles.md)
  and synthesize **3–10 fresh, standalone candidates** rooted directly in the
  sub-track's core problem and human intuition (using the 10 OpenReview papers
  solely as background frontier awareness, NOT as papers to modify or patch)—each
  obeying Calibration Rules 1, 3, and 4 (`让模型学会...` OR `基于...的...` +
  1 short line stating the lightweight training/inference work).

### Step 4: Biased Induction & 1-Page Pitch Card (偏置归纳与一页杀招)

Consult [intuition_motifs.md](./references/intuition_motifs.md) and
[naming_and_judo.md](./references/naming_and_judo.md). Once one angle is picked,
output ONE compact Pitch Card:

1. **Bias Anchor Summary (3 bullets max)**:
   - **Intuition Anchor**: Serious cognitive/physical principle (1 sentence).
   - **Baseline Pathology**: Vivid structural disease name.
   - **Weakness Judo**: Why this lightweight intervention works as a clean,
     self-contained principle without heavy retraining from scratch.
2. **3 Title Candidates**: 1 punchy question/principle title + 2 crisp mechanism titles.
3. **4-Sentence Abstract Blueprint** (venue-ready English): Assumption → Pathology
   → *"Inspired by [Intuition], we propose [ACRONYM], which [honest lightweight delta]..."* → Outcome.
4. **Overview 3-Box Blueprint**: Left (Data/Failure/Problem Engine) → Middle
   (Foundation backbone + 1 highlighted lightweight hook/token/adapter + 1 conceptual manifold visual) → Right (Closed-loop outcome).
5. **MVE Minimum Viable Evidence**:
   - **1 Smoking-Gun Diagnostic Plot**: The visual that proves the intuition.
   - **3+1 Minimal Ablation Table**: Full | `w/o Core Hook` | `w/o Steering/Reward` | `Equal-Budget Naive Control` (kills *"just more data / LoRA / inference budget!"*).

### Step 5: 60-Second Reviewer #2 Whetstone (结尾两行防翻车)

End with strictly TWO short lines calibrated to current reviewer standards:
- **Fatal Question**: The sharpest *"Isn't this just [X]?"* a current ICLR/ICML/NeurIPS reviewer will raise.
- **Judo Counter**: 1-sentence factual defense backed by Row 4 of the MVE table.
