# Fast Paper (快科研 · 反死板偏置归纳)

**Fast Paper** 是一个轻量级 AI 科研构思与叙事打包 Skill。

针对现有科研框架**太重、防御性太强**、以及普通大模型脑暴容易陷入**“见到坏性质就一刀切删掉”的直线八股思维**，Fast Paper 提供一套反死板工作流：

- **OpenReview 三大会 10 篇风向校准（不改写现有论文）**：内置零依赖脚本拉取 ICLR / ICML / NeurIPS 最新 10 篇已接收论文与审稿意见，只用于把握最新底座、命题颗粒度和审稿口味，不搞“论文 A 改 A+”补丁。
- **反死板偏置归纳四式**：强制混合**缺陷武器化**（如把“高粘性”变成广谱分子胶/先粘再修）、**先放后收**、**连续旋钮**与**逆向反直觉**，配合 1–3 天轻量后训练（LoRA / DPO / GRPO / 条件 Token）或推理 Hook。
- **极简大白话输出**：每个方向只给 1 句锋利标题 + 1 句 30 字左右的大白话做法，选定后再展开 1 页 Pitch 卡片与 60 秒 Reviewer #2 磨刀石。

---

## 核心准则（Calibration Rules）

1. **轻量后训练与推理上限**：支持 1–3 天可跑完的 LoRA / SFT / DPO / GRPO / 条件 Token + 推理引导，不做从头预训练千亿底座。
2. **OpenReview 10 篇只做背景校准**：用 `scripts/fetch_openreview.py` 跨 ICLR、ICML、NeurIPS 看清风向，但新点子必须独立原创。
3. **反死板四式强制多样化**：禁止所有点子千篇一律“消除毛病 X / 加个检查器 Y”。
4. **候选一句话直给大白话**：标题固定二选一，正文只附 1 句 25–35 字大白话做法：
   - `让模型学会 [核心直觉能力]`
   - `基于 [极简新机制] 的 [当前赛道任务]`

---

## 工作流程

1. **两级赛道选择器**：先选 6 大类，再选细分赛道（如 Embodied AI 下的 **VLA / WAM / RUA**，AI4Science 下的 **4A 小分子 / 4B 蛋白质 / 4C 材料与 PDE**）。
2. **实时精读 OpenReview 三大会 10 篇**：运行 `python3 skills/fast-paper/scripts/fetch_openreview.py --track 4B --total 10 --with-reviews 3` 校准最新语境。
3. **反死板独立脑暴**：跨“缺陷武器化 / 先放后收 / 可调旋钮 / 逆向反直觉”输出极简大白话候选。
4. **偏置归纳 & 1 页 Pitch 卡片**：直觉锚点 + 3 标题 + 4 句摘要 + Overview 三栏图 + `3+1` 最小消融表 + 60 秒 Reviewer #2 磨刀石。

---

## 输出示例（以 `4B. 蛋白质方向` 为例）

1. **让模型学会高粘性蛋白设计**
   - 把传统极力压制的广谱高粘附特征专门做轻量 RL 强化，用来生成分子魔术贴、生物胶水与通用捕获探针。
2. **让模型学会“先粘住再变专一”的进化结合**
   - 难靶点先用低约束生成高粘性雏形稳稳挂住表面，再用轻量微调靠少数突变剪掉多余脱靶粘性。
3. **基于“可编程粘性旋钮”的蛋白设计**
   - 加一个粘性强度 Token 做轻量微调，拧高长出广谱多靶点捕获蛋白，拧低收拢成高特异靶向药。
4. **让模型学会保留“适度构象松弛”适配动态靶标**
   - 不一味追极高静态自信分，用微扰构象做轻量 LoRA 微调，保留能随靶标呼吸形变的柔性结合能力。
5. **把预测低分“乱序区”当成诱导契合接口来设计**
   - 不再盲目过滤低 pLDDT 乱序段，轻量微调专门利用柔性无序尾段做出“遇到靶标才折叠”的诱导结合体。
6. **让模型学会从“表达沉淀失败蛋白”里反向学习**
   - 不只拿成功可溶蛋白做训练，把高分却沉淀失败的序列留作恢复教材，加个条件 Token 轻量微调拉回可表达区。
7. **基于“骨架稳固-口袋张力”旋钮的功能蛋白设计**
   - 用一个权重 Token 轻量微调，要耐高温就拧紧骨架稳固度，要高催化活性就放宽功能口袋微调。
8. **让模型学会“先长通用底盘再换结合接口”**
   - 先轻量生成高稳定易表达的通用蛋白脚手架，再只针对不同目标表面微调一小段替换接口，告别每次从零设计。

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
        ├── SKILL.md                         # 主流程与反死板四式铁律
        ├── agents/openai.yaml               # Codex 调用元数据
        ├── examples/
        │   └── protein_anti_stiffness_examples.md  # 标杆输出示例（反死板 8 条标准写法）
        ├── scripts/
        │   └── fetch_openreview.py          # 零依赖 OpenReview 三大会 10 篇检索脚本
        ├── tests/
        │   └── test_fetch_openreview.py     # 单元测试
        └── references/
            ├── tracks.md                    # 两级赛道树与各方向痛点靶子
            ├── intuition_motifs.md          # 反死板偏置归纳四式与母题库
            ├── naming_and_judo.md           # 顶会学术命名、弱点反杀表与 Pitch 模板
            └── domain_angles.md             # 全赛道反死板极简杀招库
```

---

## 安装方式（按需手动安装）

### Antigravity

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p ~/.gemini/config/skills
cp -R fast-paper/skills/fast-paper ~/.gemini/config/skills/fast-paper
```

### Codex

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R fast-paper/skills/fast-paper "${CODEX_HOME:-$HOME/.codex}/skills/"
```

### Claude Code

```bash
git clone https://github.com/XingqiaoLin/fast-paper.git
mkdir -p ~/.claude/skills
cp -R fast-paper/skills/fast-paper ~/.claude/skills/fast-paper
```
