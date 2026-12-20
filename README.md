# Fast Paper (快科研 · 偏置归纳)

**Fast Paper** 是一个轻量级 AI 科研构思与叙事打包 Skill。

针对现有大型科研 Skill（如强制多轮 preflight、十几个子 Skill 互调、早期过强合规审查的框架）**太重、防御性太强、容易扼杀灵感**的问题，`Fast Paper` 反其道而行之：

- **前 95% 全力做「偏置归纳（Biased Induction）」**：两级选定赛道后，将极简的工程改动（10–30 行推理脚本、前向 hook、轻量 memory 或测试时触发器）锚定到**严肃、学术且一眼能懂的认知/物理直觉**上，快速完成顶会级命名、弱点反杀与最小实验闭环。
- **最后 5% 才放行「60 秒 Reviewer #2 磨刀石」**：守住底线（**不造假数据、不虚构指标**）并给出一行同等算力/数据的防反杀对照实验。

---

## 核心准则（Calibration Rules）

1. **工程极简（~15 行上限）**：默认只构思周末可落地的推理/轻量微调改动，不无端堆叠重训大模型或复杂工程流水线。
2. **概念极新（2025–2026 前沿）**：全赛道直接贴齐当前最新范式（VLA / WAM / RUA、RLVR / Computer-Use、Visual CoT / Video Flow、Boltz / AF3 / ESM3、自适应 KV / 合成数据防退化）。
3. **直觉严肃且普世**：能直接写进 NeurIPS / ICML / Nature Computational Science 摘要的科学/认知直觉——既不用油腻口语段子，也不堆砌冷僻黑话。
4. **候选一句话锋利输出**：每个方向选项固定二选一（越短越锋利）：
   - `让模型学会 [核心直觉能力]`
   - `基于 [极简新机制] 的 [当前赛道任务]`

---

## 两级赛道选择器 (Two-Stage Track Selection)

1. **先选大类（Stage 1）**：
   - `1` Embodied AI & Robotics（具身智能与机器人）
   - `2` LLM Reasoning, Agents & Post-Training（大模型推理、智能体与后训练）
   - `3` Multimodal & Computer Vision（多模态与视觉生成）
   - `4` AI4Science（科学智能）
   - `5` Core ML, Representation & Systems（基础机器学习与推理系统）
   - `6` Custom / Cross-Domain（自定义交叉方向）
2. **再在大类里挑细分赛道（Stage 2）**（附带当前审稿靶子）：
   例如选择 `1. Embodied AI` 后展开 **VLA / WAM / RUA / Manipulation & Sim2Real**；选择 `4. AI4Science` 后展开 **Molecular Design / Protein (Boltz, AF3, ESM3) / Materials, PDE & AI Scientist**。
3. **快速跳过**：提问里已带方向和改动时，自动锁定赛道直出 Pitch。

---

## 输出产物：1 页高密度 Pitch 卡片

1. **偏置归纳锚点**：严肃人类/物理直觉 + Baseline 病理命名 + 弱点反杀
2. **3 个候选标题 + 4 句顶会摘要骨架**
3. **Overview 三栏图结构**（问题/数据引擎 → 冻结主干 + 1 个轻量 Hook + 直觉流形图 → 闭环输出）
4. **MVE 最小实验闭环**：1 张“一图杀敌”直觉验证图 + `3+1` 最小消融表
5. **60 秒 Reviewer #2 磨刀石**：最致命的 *"Isn't this just X?"* 追问 + 1 句对照反杀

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
        └── references/
            ├── tracks.md                    # 两级赛道树与各方向痛点靶子
            ├── intuition_motifs.md          # 严肃直觉母题库（工程改动 -> 认知/物理原理）
            ├── naming_and_judo.md           # 顶会学术命名、弱点反杀表与 Pitch 模板
            └── domain_angles.md             # 全赛道 2026 前沿极简杀招库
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

## 使用示例

- 冷启动（两级交互选方向）：
  ```text
  用 fast-paper 帮我构思一篇新论文，先让我选方向。
  ```
- 指定大类/细分方向从零脑暴：
  ```text
  用 fast-paper 跑一下 AI4Science -> Protein，给我 3 个极简工程 × 最新概念的点子。
  ```
- 带改动直出 Pitch（例如 Embodied AI - VLA / WAM / RUA）：
  ```text
  用 fast-paper：我在 VLA 里只加了个失败轨迹切片和推理时固定高分 token v=1.0，帮我做偏置归纳并输出 1 页 Pitch 卡片。
  ```
