# Fast Paper (快科研 · 偏置归纳)

**Fast Paper** 是一个轻量级 AI 科研构思与叙事打包 Skill。

针对现有大型科研 Skill（如强制多轮 preflight、十几个子 Skill 互调、早期过强合规审查的框架）**太重、防御性太强、容易扼杀灵感**的问题，`Fast Paper` 反其道而行之：

- **前 95% 全力做「偏置归纳（Biased Induction）」**：先选大类与细分方向，再把极简的工程改动（加个 memory、固定一个 token、加个 cache、切一段轨迹）强行锚定到高辨识度的**人类直觉**上，完成顶会级命名、弱点柔道反杀与 Overview 图设计。
- **最后 5% 才放行「60 秒 Reviewer #2 磨刀石」**：只负责守住底线（**不造假数据、不虚构指标**）并给出一句防反杀对照实验，绝不在起步阶段浇冷水。

---

## 核心特性：两级赛道选择器 (Two-Stage Track Selection)

使用时不需要自己写长篇背景，Skill 会按两级菜单收敛：

1. **先选大类（Stage 1）**：
   - `1` Embodied AI & Robotics（具身智能与机器人）
   - `2` LLM Reasoning, Agents & Post-Training（大模型推理、智能体与后训练）
   - `3` Multimodal & Computer Vision（多模态与视觉生成）
   - `4` AI4Science（科学智能）
   - `5` Core ML, Representation & Systems（基础机器学习与推理系统）
   - `6` Custom / Cross-Domain（自定义交叉方向）
2. **再在大类里挑细分赛道（Stage 2）**：
   例如选择 `1. Embodied AI` 后，会进一步聚焦到并直接给出各方向的**当前审稿靶子（Paradigm Blind Spot）**：
   - **VLA** (Vision-Language-Action)
   - **WAM** (World Action Models)
   - **RUA** (Robot-Use Agents / Code-as-Policy)
   - **Manipulation & Sim2Real RL**
3. **快速跳过**：如果你的提问里已经直接写了赛道和改动（例如 *"我在做 WAM 的特征缓存，帮我水一篇"*），Skill 会自动锁定赛道并直接进入**偏置归纳引擎**。

---

## 输出产物：1 页高密度 Pitch 卡片

每次运行直接产出可拿来讨论/画图/开跑的最小闭环，不浪费 Token 写八股文：

1. **3 个人类直觉锚点候选**（认知 / 几何流形 / 生物控制反射三象限任选其一，含 Baseline 病理命名 + 三段式学术黑话 + 劣势柔道反杀）
2. **3 个 Title 候选 + 4 句顶会摘要模板**
3. **Figure 1 / Overview 三栏蓝图**（Data/Failure Engine → 无侵入核心 Hook + 直觉示意图 → 闭环推理）
4. **MVE 最小实验闭环**：1 张“一图杀敌”直觉验证图 + `3+1` 最小消融表
5. **60 秒 Reviewer #2 保险丝**：最致命的 *"Isn't this just X?"* 追问 + 1 句反杀 + 1 行对照实验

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
        ├── SKILL.md                         # 极简主流程（无前置官僚税）
        ├── agents/openai.yaml               # Codex 调用元数据
        └── references/
            ├── tracks.md                    # 两级赛道树与各方向审稿靶子
            ├── intuition_motifs.md          # 人类直觉母题库（工程改动 -> 认知/物理隐喻）
            ├── naming_and_judo.md           # 顶会黑话词典 + 劣势反杀表 + 摘要/MVE模板
            └── domain_angles.md             # 各大类（含 VLA/WAM/RUA 等）专属直觉杀器与审稿追问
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
- 带改动直出 Pitch（例如 Embodied AI - VLA）：
  ```text
  用 fast-paper：我在 VLA 里只加了个失败轨迹切片和推理时固定高分 token v=1.0，帮我偏置归纳成 NeurIPS 故事线，并给 3+1 最小消融表。
  ```
- 带改动直出 Pitch（例如 Embodied AI - WAM / RUA）：
  ```text
  用 fast-paper：我是 RUA 方向，只是在 ROS 2 报错后把失败日志存进 memory 让 agent 下次别再撞墙，怎么包装才不像普通 Reflexion？
  ```
