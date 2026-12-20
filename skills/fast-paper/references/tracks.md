# Two-Stage AI Paper Track Taxonomy (两级科研赛道树)

Use this taxonomy for **Step 1**. Never dump all sub-tracks upfront; present
**Stage 1** first, then expand ONLY the chosen Macro-Track in **Stage 2**.

---

## Stage 1: Macro-Tracks (一级大类)

Present this menu verbatim (or adapted via an interactive selector):

1. **Embodied AI & Robotics（具身智能与机器人）** — VLA / WAM / RUA / Dexterous Manipulation & Sim2Real
2. **LLM Reasoning, Agents & Post-Training（大模型推理、智能体与后训练）** — Agentic Workflows / RLVR & Test-Time Scaling / Memory & Context / Alignment & Efficiency
3. **Multimodal & Computer Vision（多模态与视觉生成）** — MLLM & Visual CoT / Diffusion & Flow Matching / 3D-4D Spatial & Driving
4. **AI4Science（科学智能）** — Molecular & Drug Design / Protein & Biomolecules / Materials, PDE & AI Scientist Loops
5. **Core ML, Representation & Systems（基础机器学习与推理系统）** — KV-Cache & Speculative Decoding / Data-Centric & Continual Learning
6. **Custom / Cross-Domain（自定义交叉方向）** — Audio, Graph, Security, HCI, or hybrid tracks

---

## Stage 2: Sub-Tracks & Current Paradigm Blind Spots (二级子类与痛点靶子)

### 1. Embodied AI & Robotics
| ID | Sub-Track | What It Actually Is | Current Paradigm Blind Spot (痛点靶子) |
| :--- | :--- | :--- | :--- |
| **1A** | **VLA** (Vision-Language-Action) | Direct visuomotor policies mapping `(obs, lang) -> action` (e.g., OpenVLA, pi0-style) | Reactive open-loop amnesia & success-only bias; freezes or spirals once an object slips or drifts |
| **1B** | **WAM** (World Action Models) | Video/dynamics world models coupled with action generation (joint or cascaded) | Hallucinated contact physics, visual pixel redundancy, and crippling diffusion denoising latency |
| **1C** | **RUA** (Robot-Use Agents / Code-as-Policy) | General coding/reasoning agents driving ROS 2 & robot stacks via tools/scripts | Stateless sandbox illusion: treats physical hardware like pure Python without closed-loop verification, latency bounds, or persistent failure memory |
| **1D** | **Manipulation & Sim2Real RL** | Tactile/visuotactile control, whole-body RL, residual adaptation | Reward hacking, brittle contact-rich sim-to-real shifts, sample-inefficient real-world adaptation |

### 2. LLM Reasoning, Agents & Post-Training
| ID | Sub-Track | What It Actually Is | Current Paradigm Blind Spot (痛点靶子) |
| :--- | :--- | :--- | :--- |
| **2A** | **Agentic Workflows & Computer-Use** | Coding, browser, GUI, OS, and multi-agent tool-use loops | Context explosion, silent error compounding across steps, repeating identical mistakes across tasks |
| **2B** | **Test-Time Scaling & RLVR Reasoning** | CoT, GRPO/RLVR, PRM, tree search, latent reasoning | Overthinking easy tokens, degenerative rambling, uncalibrated self-verification |
| **2C** | **Memory, RAG & Context Engineering** | Episodic/procedural memory, RAG compression, context pruning | Passive retrieval noise; stores everything indiscriminately without forgetting or causal distillation |
| **2D** | **Alignment, Steering & Efficiency** | DPO/RLHF variants, representation steering, quantization/pruning | Alignment tax & capability collapse; blunt uniform regularization destroys sparse critical circuits |

### 3. Multimodal & Computer Vision
| ID | Sub-Track | What It Actually Is | Current Paradigm Blind Spot (痛点靶子) |
| :--- | :--- | :--- | :--- |
| **3A** | **MLLM & Visual Reasoning** | Visual CoT ("thinking with images"), video MLLMs, omni models | Language-prior dominance (ignores pixels), visual token flooding, weak fine-grained grounding |
| **3B** | **Image / Video Diffusion & Flow** | Controllable generation, step distillation, feature caching, editing | Uniform denoising waste across spatially/temporally static regions; identity/physics drift |
| **3C** | **3D / 4D Spatial & Autonomous Driving** | 3DGS, occupancy, end-to-end driving VLA/WM | View-inconsistent geometry, brittle long-tail corner cases, lack of causal counterfactual checks |

### 4. AI4Science
| ID | Sub-Track | What It Actually Is | Current Paradigm Blind Spot (痛点靶子) |
| :--- | :--- | :--- | :--- |
| **4A** | **Molecular Design & Drug Discovery** | Multi-objective lead optimization, pocket generation, retrosynthesis | Optimizes surrogate metrics into synthetically dead or non-drug-like chemical corners |
| **4B** | **Protein & Biomolecular Engineering** | All-atom co-folding (Boltz/AF3), multimodal pLMs (ESM3), binder design | Irreversible denoising error lock-in, promiscuous binding reward hacking, and brittle single-pass hallucinations |
| **4C** | **Materials, PDE & AI Scientist** | Neural operators, autonomous lab loops, scientific hypothesis agents | Long-rollout conservation drift; ungrounded hypothesis sprawl without falsification economy |

### 5. Core ML, Representation & Systems
| ID | Sub-Track | What It Actually Is | Current Paradigm Blind Spot (痛点靶子) |
| :--- | :--- | :--- | :--- |
| **5A** | **Inference Systems & Speculative Decoding** | KV-cache eviction, prefill-decode scheduling, multi-token drafting | Uniform compute/memory allocation across tokens with drastically unequal semantic entropy |
| **5B** | **Data-Centric, Synthetic Data & Continual** | Data selection, curriculum, self-play/synthetic loops | Recursive model collapse, hard-vs-noisy sample ambiguity, plasticity-stability deadlock |

### 6. Custom / Cross-Domain
If selected, ask the user to name their exact target sub-field and venue (e.g., *Audio/Speech*, *Graph ML*, *AI Security*, *HCI*), then immediately synthesize its 1-line Paradigm Blind Spot before entering Step 2.
