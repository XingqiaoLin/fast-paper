# Fast Paper (快科研 · 偏置归纳)

**Fast Paper** 是一个轻量级 AI 科研构思与叙事打包 Skill。

针对现有大型科研 Skill（如强制多轮 preflight、十几个子 Skill 互调、早期过强合规审查的框架）**太重、防御性太强、容易扼杀灵感**的问题，`Fast Paper` 反其道而行之：

- **先读最近三大会（ICLR / ICML / NeurIPS）10 篇 OpenReview 论文（只做背景校准）**：通过内置零依赖脚本实时拉取最新顶会已接收论文，用来了解当前流行底座、命题颗粒度和审稿口味，**不改写也不硬蹭某篇具体顶会论文**，保证新点子独立干净。
- **前 95% 全力做「偏置归纳（Biased Induction）」**：支持推理 Hook 或 1–3 天轻量后训练（LoRA / SFT / DPO / GRPO / 条件 Token），将其锚定到**严肃、学术且一眼能懂的认知/物理直觉**上。
- **最后 5% 才放行「60 秒 Reviewer #2 磨刀石」**：守住底线（**不造假数据、不虚构论文或指标**）并给出一行同等算力/数据的防反杀对照实验。

---

## 核心准则（Calibration Rules）

1. **轻量后训练与推理上限（不强求 training-free）**：允许 1–3 天可跑完的 LoRA / SFT / DPO / GRPO (RLVR) / 条件 Token / 失败恢复数据构造 + 推理引导，拒绝从头预训练千亿底座。
2. **强制先读三大会 10 篇 OpenReview 论文（只校准风向，不做缝合补丁）**：脑暴前先运行 `scripts/fetch_openreview.py` 跨 ICLR、ICML、NeurIPS 大致了解同赛道最近 10 篇研究与审稿人关注点；产出方向本身保持独立原创，不做“把某篇已有论文 A 改成 A+”的小修小补。
3. **直觉严肃且普世**：能直接写进 NeurIPS / ICML / ICLR / Nature Computational Science 摘要的科学/认知直觉——既不用油腻口语段子，也不堆砌冷僻黑话。
4. **候选一句话锋利输出（不堆从句、直给大白话）**：每个方向选项固定二选一，并只附 **1 句 30 字左右的大白话做法**：
   - `让模型学会 [核心直觉能力]`
   - `基于 [极简新机制] 的 [当前赛道任务]`

---

## 工作流程

1. **两级赛道选择器（Two-Stage Track Selection）**：先选 6 大类之一，再选细分赛道（附当前痛点靶子；如 Embodied AI 下的 **VLA / WAM / RUA**，AI4Science 下的 **4A 分子 / 4B 蛋白 / 4C 材料与 PDE**）。
2. **实时精读 OpenReview 三大会 10 篇**：运行 `python3 skills/fast-paper/scripts/fetch_openreview.py --track 4A --total 10 --with-reviews 3`，提炼近期赢面改动、叙事套路与审稿人高频追问。
3. **锁定极简改动 / 脑暴候选**：用一句话锋利格式输出方向与轻量实现路径。
4. **偏置归纳 & 1 页 Pitch 卡片**：直觉锚点 + 3 候选标题 + 4 句顶会摘要骨架 + Overview 三栏图 + `3+1` 最小消融表。
5. **60 秒 Reviewer #2 磨刀石**：结合真实 OpenReview 审稿意见，输出最致命追问与 1 行对照反杀。

---

## 仓库结构

```text
fast-paper/
├── plugin.json                              # Antigravity 原生插件清单
├── .codex-plugin/plugin.json                # Codex 插件清单
├── LICENSE
├── README.md
└── skills/
    └── fast-paper/
        ├── SKILL.md                         # 主流程与校准铁律
        ├── agents/openai.yaml               # Codex 调用元数据
        ├── scripts/
        │   └── fetch_openreview.py          # 零依赖 OpenReview 三大会 10 篇检索与审稿意见抓取脚本
        ├── tests/
        │   └── test_fetch_openreview.py     # 单元测试
        └── references/
            ├── tracks.md                    # 两级赛道树与各方向痛点靶子
            ├── intuition_motifs.md          # 严肃直觉母题库（机制 -> 认知/物理原理）
            ├── naming_and_judo.md           # 顶会学术命名、弱点反杀表与 Pitch 模板
            └── domain_angles.md             # 全赛道 2026 轻量前沿杀招库
```

---

## 安装方式（按需手动安装）

### 方式 A：作为 Antigravity Skill 安装

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p ~/.gemini/config/skills
cp -R fast-paper/skills/fast-paper ~/.gemini/config/skills/fast-paper
```

或作为项目级 Skill 放入仓库 `.agents/skills/fast-paper/`。

### 方式 B：作为 Codex Skill / Plugin 安装

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R fast-paper/skills/fast-paper "${CODEX_HOME:-$HOME/.codex}/skills/"
```

### 方式 C：作为 Claude Code Skill 安装

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p ~/.claude/skills
cp -R fast-paper/skills/fast-paper ~/.claude/skills/fast-paper
```

---

## 单独测试 OpenReview 检索脚本

```bash
python3 skills/fast-paper/scripts/fetch_openreview.py --track 4A --total 10 --with-reviews 3
python3 skills/fast-paper/scripts/fetch_openreview.py --track 4B --total 10 --with-reviews 3
```

支持全部内置子赛道代号（`1A`–`1D`、`2A`–`2D`、`3A`–`3C`、`4A`–`4C`、`5A`–`5B`），也可直接传入 `--query "your keywords"` 检索任意交叉方向在最近 ICLR / ICML / NeurIPS 的 10 篇已接收论文与真实审稿意见。
