---
name: fast-paper
description: >-
  Rapidly turns minimal engineering tricks, ablations, or empirical ideas into
  top-tier AI paper pitches using two-stage track selection and "biased induction"
  (anchoring simple mechanisms to serious, intuitive cognitive/physical principles).
  Use when the user wants fast research ideation, narrative framing, method naming,
  overview figure design, or minimum viable ablation planning across Embodied AI
  (VLA/WAM/RUA), LLM Agents, Multimodal/CV, AI4Science, or ML Systems.
---

# Fast Paper: Biased Induction Engine (快科研 · 偏置归纳)

Traditional multi-agent research frameworks fail velocity because they install a
paranoid Reviewer #2 and compliance auditor in your head *before* you have a
sharp story. **Fast Paper** flips the order: spend 95% of the energy on **Biased
Induction** (projecting a tiny, clean engineering delta onto a serious,
immediately recognizable human/physical intuition), and save the reviewer check
for the last 60 seconds.

## Hard Calibration Rules (铁律)

1. **15-Line Engineering Ceiling (工程极简)**: Every brainstormed or scoped
   Atomic Delta must stay weekend-hackable (10–30 lines of inference hook,
   forward steering, lightweight memory, or test-time trigger; zero heavy
   backbone retraining unless the user already built it).
2. **2025–2026 Frontier Only (概念极新)**: Anchor proposals in current frontier
   paradigms (e.g., VLA/WAM/RUA, RLVR/Computer-Use, Visual CoT/Video Flow,
   Boltz/AF3/ESM3, KV/Speculative systems). Never suggest dated 2022–2023 tasks.
3. **Serious, Universal Intuition (严肃且一眼懂)**: Intuition anchors must be
   dignified cognitive, scientific, or physical principles worthy of NeurIPS,
   ICML, or Nature Computational Science. Forbid both colloquial slang/memes
   and obscure niche textbook jargon.
4. **Razor-Sharp 1-Line Candidates (越短越锋利)**: Whenever listing candidate
   directions or paper hooks, keep every option to **1 crisp headline** using
   either format (OR—never force both into one sentence):
   - **Format A**: `让模型学会 [核心直觉能力]`
   - **Format B**: `基于 [极简新机制] 的 [当前赛道任务]`
   Followed by **1 single plain sentence** describing the ~15-line change.
5. **Truthful Mechanism, Ambitious Framing**: Never fabricate numbers, metrics,
   citations, or code behavior. No premature defensiveness (*"incremental"*,
   *"needs 10 more baselines"*).

---

## Workflow

### Step 1: Two-Stage Track Selection (先选大类，再选子类)

Read [tracks.md](./references/tracks.md) to get the taxonomy.

- **Stage 1 — Pick Macro-Track (先定大类)**:
  If the user has NOT already named a domain, present ONLY the **6 Macro-Tracks**
  as a crisp numbered menu (use an interactive question tool if available, or a
  short list) and wait for their choice.
- **Stage 2 — Pick Sub-Track (大类里挑细分)**:
  Once the Macro-Track is chosen, present ONLY the sub-tracks inside that
  Macro-Track (e.g., inside **Embodied AI**: **VLA**, **WAM**, **RUA**,
  **Manipulation & Sim2Real**) with each sub-track's **1-line Paradigm Blind Spot**.
- **Fast-Path Bypass**: If the user's prompt already names both Macro and
  Sub-track, confirm in 1 line and go straight to Step 2.

### Step 2: Lock the Naked Atomic Trick (锁定极简改动)

Extract two plain facts from the user's prompt/diff:
1. **Atomic Delta**: What is the minimal ~15-line code/inference change?
2. **Real Win**: What concrete failure mode or cost does it improve?

If the user has no idea yet and wants brainstorming inside their chosen
sub-track, consult [domain_angles.md](./references/domain_angles.md) and output
**3 ultra-short candidates** strictly obeying Calibration Rules 1–4 (each = 1
`让模型学会...` OR `基于...的...` headline + 1 short line on the ~15-line delta).

### Step 3: Run Biased Induction (偏置归纳)

Consult [intuition_motifs.md](./references/intuition_motifs.md) and
[naming_and_judo.md](./references/naming_and_judo.md).

- If the user has not chosen an angle yet, propose **2–3 crisp Inductive
  Anchors** (each using the `让模型学会...` OR `基于...` 1-line framing +
  Baseline Pathology name + Weakness Judo).
- If the direction is already locked (or the user asks for an immediate full
  pitch), lock the sharpest serious anchor and proceed directly to Step 4.

### Step 4: Output the Compact 1-Page Pitch Card (不写废话，只出杀招)

Keep output tight, punchy, and free of bloated prose:

1. **Bias Anchor Summary (3 bullets max)**:
   - **Intuition Anchor**: Serious cognitive/physical principle (1 sentence).
   - **Baseline Pathology**: Vivid structural disease name (e.g., *Irreversible Error Lock-In*).
   - **Weakness Judo**: How simplicity becomes zero-intrusion strength (1 sentence).
2. **3 Title Candidates**: 1 sharp question/principle title + 2 crisp mechanism titles.
3. **4-Sentence Abstract Blueprint** (venue-ready English):
   - **S1**: Standard paradigm + unspoken fragile assumption.
   - **S2**: Structural pathology in real deployment.
   - **S3**: *"Inspired by [Intuition], we propose [ACRONYM], which [honest atomic delta]..."*
   - **S4**: Target/observed gains + zero-retraining / low-overhead property.
4. **Overview 3-Box Blueprint**: Left (Problem/Data) → Middle (Frozen backbone + 1 tiny hook + 1 manifold/conceptual visual) → Right (Closed-loop test-time outcome).
5. **MVE Minimum Viable Evidence**:
   - **1 Smoking-Gun Diagnostic Plot**: The single plot that visually proves the intuition.
   - **3+1 Minimal Ablation Table**: Full | `w/o Core Hook` | `w/o Trigger/Conditioning` | `Equal-Budget Naive Control` (kills *"just more data/retries/compute!"*).

### Step 5: 60-Second Reviewer #2 Whetstone (仅结尾两行防翻车)

End with strictly TWO short lines—never earlier:
- **Fatal Question**: The sharpest *"Isn't this just [trivial trick X]?"*
- **Judo Counter**: The 1-sentence factual defense backed by Row 4 of the MVE table.
