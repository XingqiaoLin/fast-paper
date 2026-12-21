---
name: fast-paper
description: >-
  Rapidly turns lightweight engineering or post-training ideas into fresh,
  non-cliche top-tier AI paper pitches using two-stage track selection,
  OpenReview 3-conference calibration, and contrarian "biased induction". Use
  when the user wants fast research ideation, narrative framing, method naming,
  overview figure design, or minimum viable ablation planning across Embodied
  AI (VLA/WAM/RUA), LLM Agents, Multimodal/CV, AI4Science, or Systems.
---

# Fast Paper: Biased Induction Engine (快科研 · 反死板偏置归纳)

Standard LLM brainstorming is **stiff and predictable**—it always suggests
polite linear fixes (*"avoid error X, add filter Y, boost metric Z"*).
**Fast Paper** breaks that linearity: after calibrating on 10 recent OpenReview
papers across **ICLR, ICML, and NeurIPS**, it applies **Contrarian Biased
Induction**—weaponizing flaws, splitting one-shot perfection into two-stage
evolution, turning binary taboos into tunable dials, and pairing serious
intuitions with lightweight post-training or inference hooks.

## Hard Calibration Rules (铁律)

1. **Lightweight Post-Training & Inference Ceiling (轻量改动上限)**:
   Target **1–3 days of realistic work** on top of 2025–2026 foundation models:
   **LoRA / SFT / DPO / GRPO (RLVR) / Conditional Tokens / Small Adapters /
   Data Engines + Inference Hooks**. Avoid pretraining giant backbones from scratch.
2. **OpenReview Background Calibration Only (三大会 10 篇只做背景校准)**:
   Fetch and read **10 recent OpenReview papers across ICLR, ICML, and NeurIPS**
   via [fetch_openreview.py](./scripts/fetch_openreview.py) strictly to absorb
   current base models, frontier taste, and reviewer pitfalls—**never** write
   ideas as incremental patches (*"Paper A++"*) of a retrieved paper.
3. **Anti-Stiffness Rule — Ban Polite Linear Clichés (反死板铁律)**:
   Never let all candidates fall into *"eliminate bad property X / add checker Y"*.
   Force diversity across the **4 Biased-Induction Operators** in [intuition_motifs.md](./references/intuition_motifs.md):
   - **Weaponize the Flaw (缺陷武器化)**: Flip a "bad" model tendency (e.g.,
     protein stickiness, generative noise, over-exploration) into an intentional superpower.
   - **Broad-First Then Prune (先放后收)**: Stop trying to hit perfection in
     step 0—first unleash broad/sticky capture, then minimally prune.
   - **Tunable Dial (可调旋钮)**: Convert a binary taboo into a continuous
     conditioning dial (`knob high` vs `knob low`).
   - **Contrarian Inversion (逆向反直觉)**: Challenge the field's sacred metric
     (e.g., *"excessive local confidence hurts functional plasticity"*).
4. **Serious Intuition, Zero Slang**: Ground every idea in a dignified
   scientific or cognitive principle worthy of NeurIPS/ICML/ICLR—no meme slang
   and no obscure jargon walls.
5. **Razor-Sharp 1-Line Candidates (越短越锋利，大白话直给)**:
   Every candidate MUST use ONE crisp headline (`让模型学会 [能力]` OR
   `基于 [极简机制] 的 [任务]`) followed by **STRICTLY ONE short spoken-plain
   sentence** (~25–35 Chinese characters or ~15–20 English words).

---

## Workflow

### Step 1: Two-Stage Track Selection (先选大类，再选子类)

Read [tracks.md](./references/tracks.md).
- **Stage 1 — Pick Macro-Track**: Present ONLY the **6 Macro-Tracks** if no
  domain is named yet.
- **Stage 2 — Pick Sub-Track**: Present ONLY sub-tracks inside the chosen
  Macro-Track with each sub-track's **1-line Paradigm Blind Spot**.
- **Fast-Path Bypass**: If both Macro and Sub-track are clear, confirm in 1 line
  and jump to Step 2.

### Step 2: OpenReview 10-Paper Meta Pulse (只看风向，不做缝合)

Run the zero-dependency fetcher for the chosen sub-track:

```bash
python3 ./scripts/fetch_openreview.py --track <SUBTRACK_ID> --total 10 --with-reviews 3
```

*(Use `--query "<keywords>"` for custom topics; fall back to `site:openreview.net`
web search only if API network access is blocked.)*

Output a compact **Meta Pulse** (2–3 crisp bullets on current frontier tasks,
winning deltas, and reviewer traps) plus a collapsible `<details>` list of the 10
papers (`Title` + `Venue` + `URL` + 1-line essence). Never fabricate citations.

### Step 3: Anti-Stiffness Brainstorm or Lock User Trick (独立反死板脑暴)

- **If user brought a trick**: Distill the lightweight delta in 2 plain lines
  and test whether a **Weaponize / Two-Stage / Dial** reframe sharpens its
  story before moving to Step 4.
- **If user needs ideas**: Consult [intuition_motifs.md](./references/intuition_motifs.md),
  [domain_angles.md](./references/domain_angles.md), and match the exact tone
  and brevity of [protein_anti_stiffness_examples.md](./examples/protein_anti_stiffness_examples.md).
  Output **3–8 standalone candidates** spanning ALL FOUR **Anti-Stiffness
  Operators** (without bloated sub-labels, just letting the ideas naturally
  cover *Weaponize / Broad-First / Dial / Contrarian*). Strictly enforce Rule 5
  (`1 headline + 1 short plain sentence`).

### Step 4: Biased Induction & 1-Page Pitch Card

Consult [naming_and_judo.md](./references/naming_and_judo.md) and output ONE
compact Pitch Card:
1. **Bias Anchor Summary (3 bullets max)**: Serious cognitive/biological
   principle + vivid Baseline Pathology + Weakness Judo.
2. **3 Title Candidates**: 1 punchy question/principle title + 2 crisp mechanism titles.
3. **4-Sentence Abstract Blueprint** (venue-ready English): Assumption →
   Pathology → *"Inspired by [Principle], we propose [ACRONYM], which [honest lightweight delta]..."* → Outcome.
4. **Overview 3-Box Blueprint**: Left (Problem/Data Engine) → Middle (Foundation
   backbone + 1 lightweight hook/token/LoRA + 1 conceptual trajectory visual) →
   Right (Closed-loop / tunable outcome).
5. **MVE Minimum Viable Evidence**: 1 Smoking-Gun Diagnostic Plot + `3+1` Minimal
   Ablation Table (with `Equal-Budget Naive Control`).

### Step 5: 60-Second Reviewer #2 Whetstone (仅结尾两行防翻车)

- **Fatal Question**: The sharpest *"Isn't this just [X]?"*
- **Judo Counter**: 1-sentence factual defense backed by Row 4 of the MVE table.
