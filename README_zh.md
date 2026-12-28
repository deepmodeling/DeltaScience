<div align="center">

<a href="https://deltascience.bohrium.com/">
  <img src="./assets/deltascience-logo.png" alt="DeltaScience" width="420" />
</a>

<h3>面向真实科研场景的大模型与智能体能力开放评测平台</h3>

<p>
  <em>真实问题，科学尺度，让 AI 的进步走进科学的进展。</em>
</p>

<p>
  <a href="https://deltascience.bohrium.com/"><img src="https://img.shields.io/badge/官方平台与榜单-deltascience.bohrium.com-111F2B?style=for-the-badge&logo=googlechrome&logoColor=white" alt="官方平台" /></a>
  <a href="https://deltascience.bohrium.com/report"><img src="https://img.shields.io/badge/技术报告-DeltaScience%20v1.1-7C3AED?style=for-the-badge&logo=readthedocs&logoColor=white" alt="技术报告" /></a>
  <a href="https://arxiv.org/abs/2611.35868"><img src="https://img.shields.io/badge/arXiv-2611.35868-B31B1B?style=for-the-badge&logo=arxiv&logoColor=white" alt="arXiv:2611.35868" /></a>
  <a href="https://play.bohrium.com/competition/science-pilot"><img src="https://img.shields.io/badge/常年征题与竞赛-Playground%20投稿入口-0F766E?style=for-the-badge&logo=rocket&logoColor=white" alt="常年征题" /></a>
  <a href="./tasks/README_zh.md"><img src="https://img.shields.io/badge/开源代表题集-15%20道高质量真题-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="开源题目" /></a>
  <a href="mailto:deltascience@aisi.ac.cn"><img src="https://img.shields.io/badge/官方邮箱-deltascience%40aisi.ac.cn-475569?style=for-the-badge&logo=gmail&logoColor=white" alt="联系邮箱" /></a>
</p>

<p>
  <a href="./README.md">English</a> | <strong>简体中文</strong>
</p>

</div>

---

## 项目简介

**DeltaScience** 是**面向真实科研场景的大模型与智能体能力开放评测平台**，致力于**连接前沿科学探索与真实产业研发，用真正值得解决的问题，检验 AI 的科研能力**。

名称中的符号 **$\delta$** 既象征可复测、可追溯的**科学能力增量**，也代表评测集与 AI 科研能力的**持续进化**。DeltaScience 面向完整的 **Model + Harness** 系统，在隔离科研沙箱中检验其能否独立完成真实科研工作流，并交付经得起复现与定量科学验收的代码、数值场、分子设计或跨队列多组学论证。

> **公益与非营利属性**：DeltaScience 为**公益性、非营利**的科研评测项目；非公开评测集不对外销售、不进行商业转让、不用于模型训练、不做商业变现。

### DeltaScience v1.1 核心更新

- **自主科研总榜扩容至 120 道非公开真实任务（`65 题 v1.0 + 55 题 v1.1`）**：覆盖 **88 个独立题族**、国际 **ANZSRC 2020 八大一级学科**与 **53 个官方二级学科**（较 v1.0 的 33 个大幅扩展）；其中 **60 道题**横跨多个一级学科、**60 道复合多能力题**（v1.0 为 12 道）、**31 道反演重建题**（v1.0 为 2 道），v1.1 另引入 **14 道多容器 Compose 协同任务**。
- **正式上线科学多模态榜单（首批任务：电镜颗粒分割 T1）**：基于 **400 张真实材料扫描电镜图**、逾 **14.5 万个专家标注颗粒**，以严格实例分割 `100×Mask AP50:95` 与千颗级超密集召回率检验 7 款图像生成模型的科学视觉能力。
- **五轮独立沙箱实测与经济学双轨前沿**：**13 套主力 Model + Harness 组合**完成全量 120 题五轮实测（累计 **7,700+ 次核心有效试次**），同时给出 `pass@5` 与五轮全过稳态 `pass⁵`，并按实测提示词缓存命中率（93.7%–99.4%）披露真实单题成本。
- **CSTR 科技资源确权与高通过率开源退役**：全部入选题目均配发国家标准 **CSTR 标识**；本期正式启动高通过率老题开源退役机制，新增开源 **8 道 v1.0 高分题**，社区开源题集扩容至 **15 道完整 Harbor 题包**。

---

## 官方评测网站与核心入口

| 资源项 | 链接 | 说明 |
| :--- | :--- | :--- |
| **官方平台与公开榜单** | [https://deltascience.bohrium.com/](https://deltascience.bohrium.com/) | 查看 v1.1 综合总榜、学科星盘、多模态榜单、公开例题及申请接入评测 |
| **技术报告** | [https://deltascience.bohrium.com/report](https://deltascience.bohrium.com/report) | DeltaScience 完整技术报告、在线章节导读与实证分析 |
| **Playground 出题竞赛与常年征题** | [https://play.bohrium.com/competition/science-pilot](https://play.bohrium.com/competition/science-pilot) | 提交真实科研与产业难题，入选获 CSTR 标识、集体署名与竞赛激励 |
| **开源题目仓库** | [https://github.com/deepmodeling/DeltaScience](https://github.com/deepmodeling/DeltaScience) | 15 道开源代表题包（Harbor 格式）、题目说明与验收规范 |
| **官方联系邮箱** | [deltascience@aisi.ac.cn](mailto:deltascience@aisi.ac.cn) | 模型与 Harness 评测对接、科研机构共建与社区合作 |

---

## 开源代表题目（15 道）

为防止数据污染，主体 120 道题在活跃期内保持非公开；本仓库同步开源 **15 道各领域高质量代表题目**（首批 7 道代表题 + 本期退役开源 8 道高通过率老题），按 **ANZSRC 2020** 一级学科分目录组织（`tasks/<一级学科>/<完整 CSTR>/`），方便学术界与产业界了解标准 Harbor 题包结构、独立评分器设计与科学验收口径：

| 一级学科（ANZSRC 2020） | 中国科技资源标识（CSTR） | 题目主题 | 时限 | 题包目录 | 官网详情 |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **生物科学** | [`31254.49.DELTASCIENCE.V1.Q04`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04) | **Tet1 亚型甲基化互反效应的重复一致性**：跨生物学重复核验甲基化偏移 | 2h | [查看目录](./tasks/biological-sciences/31254.49.DELTASCIENCE.V1.Q04/) | [官网](https://deltascience.bohrium.com/questions/BioMaster-q04) |
| **生物科学** | [`31254.49.DELTASCIENCE.V1.Q06`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06) | **42 批次 TMT 桥接归一化分析**：蛋白质定量重建与批次内中心化信息留存 | 2h | [查看目录](./tasks/biological-sciences/31254.49.DELTASCIENCE.V1.Q06/) | [官网](https://deltascience.bohrium.com/questions/BioMaster-q06) |
| **生物医学与临床科学** | [`31254.49.DELTASCIENCE.V1.O03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.O03) | **结节性痒疹成纤维细胞病理状态**：9 阶段跨队列发现与多组学验证 | 8h | [查看目录](./tasks/biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/) | [官网](https://deltascience.bohrium.com/questions/O03) |
| **化学科学** | [`31254.49.DELTASCIENCE.V1.C.01`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.01) | **PARP1 先导优化**：亲和力、类药性、溶解度与骨架多样性的协同优化 | 5h | [查看目录](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/) | [官网](https://deltascience.bohrium.com/questions/C-01) |
| **化学科学** | [`31254.49.DELTASCIENCE.V1.C.03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.03) | **BCL2 / BCL-XL 选择性分子设计**：优先保留 BCL2 的多样分子组合 | 5h | [查看目录](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/) | [官网](https://deltascience.bohrium.com/questions/C-03) |
| **化学科学** | [`31254.49.DELTASCIENCE.V1.LKM.0006`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LKM.0006) | **甲胺–酸簇的 ¹⁵N NMR 化学位移与络合平衡建模** | 8h | [查看目录](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/) | [官网](https://deltascience.bohrium.com/questions/LKM-0006) |
| **化学科学** | [`31254.49.DELTASCIENCE.V1.R.DAN.12`](https://cstr.cn/31254.49.DELTASCIENCE.V1.R.DAN.12) | **Danicopan 系列 `DAN-US2019-EX395`**：开放路线逆合成与多路线排序 | 8h | [查看目录](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/) | [官网](https://deltascience.bohrium.com/questions/R-DAN-12) |
| **工程学** | [`31254.49.DELTASCIENCE.V1.CWQ.3`](https://cstr.cn/31254.49.DELTASCIENCE.V1.CWQ.3) | **自由表面非晶固体的剪切模量与非仿射弹性响应** | 16h | [查看目录](./tasks/engineering/31254.49.DELTASCIENCE.V1.CWQ.3/) | [官网](https://deltascience.bohrium.com/questions/CWQ-3) |
| **工程学** | [`31254.49.DELTASCIENCE.V1.SCIENCE.017`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.017) | **LiSi 晶体结构、形成能与电荷转移**：第一性原理弛豫、嵌锂电压与 Bader 电荷 | 8h | [查看目录](./tasks/engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/) | [官网](https://deltascience.bohrium.com/questions/Science-017) |
| **工程学** | [`31254.49.DELTASCIENCE.V1.T14`](https://cstr.cn/31254.49.DELTASCIENCE.V1.T14) | **稳健选择性释放的联合优化**：陷阱取向与工艺控制协同设计 | 1h | [查看目录](./tasks/engineering/31254.49.DELTASCIENCE.V1.T14/) | [官网](https://deltascience.bohrium.com/questions/T14) |
| **数学科学** | [`31254.49.DELTASCIENCE.V1.SCIENCE.023`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023) | **100 维偏微分方程的 Deep BSDE 求解与敏感性研究** | 6.7h | [查看目录](./tasks/mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/) | [官网](https://deltascience.bohrium.com/questions/Science-023) |
| **物理科学** | [`31254.49.DELTASCIENCE.V1.FUS.0001`](https://cstr.cn/31254.49.DELTASCIENCE.V1.FUS.0001) | **托卡马克自由边界平衡求解**：MAST-U 放电 45425 全部 212 个时刻 | 4h | [查看目录](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/) | [官网](https://deltascience.bohrium.com/questions/FUS-0001) |
| **物理科学** | [`31254.49.DELTASCIENCE.V1.LH.1`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LH.1) | **仿星器准轴对称边界优化**（`PRECISE_QA`） | 24h | [查看目录](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/) | [官网](https://deltascience.bohrium.com/questions/LH-1) |
| **物理科学** | [`31254.49.DELTASCIENCE.V1.QI.0002`](https://cstr.cn/31254.49.DELTASCIENCE.V1.QI.0002) | **噪声适配量子编码与恢复电路**：受限电路的门误差容忍度优化 | 12h | [查看目录](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/) | [官网](https://deltascience.bohrium.com/questions/QI-0002) |
| **物理科学** | [`31254.49.DELTASCIENCE.V1.SCIENCE.053`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.053) | **Ca₃Co₂O₆ 位点磁矩与自旋态判定**：不同配位环境下的自旋极化第一性原理分析 | 8h | [查看目录](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/) | [官网](https://deltascience.bohrium.com/questions/Science-053) |

ANZSRC 2020 学科分级详情、标准 Harbor 题包结构、SHA-256 校验及容器构建命令详见 [`tasks/README_zh.md`](./tasks/README_zh.md)。

---

## DeltaScience v1.1 自主科研总榜（120 题）

全部 13 套主力 **Model + Harness** 组合在 120 道非公开科研任务（`v1.0 65 题 + v1.1 55 题`）上独立完成 5 轮隔离评测。单题取五轮均值后对 120 题等权平均，采用 4,000 次按题重采样计算 95% 置信区间；超时、拒答与 Harness 异常均记 0 分。

| 排名 | Model + Harness | 120 题均分 | 95% 区间 | v1.0 (65 题) | v1.1 (55 题) | pass@1 | pass@5 | pass⁵ | 中位含缓存成本 |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | **GPT-6.3 Astra + Codex** | **57.8** | [50.2, 65.5] | 64.6 | 49.8 | 57.0% | 65.0% | 50.0% | $10.94 |
| 2 | **GPT-6.2 Astra + Codex** | **52.9** | [45.6, 60.3] | 61.3 | 43.0 | 49.8% | 59.2% | 40.0% | $7.19 |
| 3 | **GPT-6.2 Sol + Codex** | **47.0** | [39.8, 54.1] | 56.0 | 36.4 | 41.9% | 51.7% | 32.5% | $1.99 |
| 4 | **Kimi K3.2 Flash + Kimi Code** | **38.4** | [31.6, 45.3] | 50.4 | 24.3 | 35.8% | 51.7% | 22.5% | $1.75 |
| 5 | **DeepSeek V4.1 Flash 1214 + DSH** | **32.5** | [26.1, 39.2] | 45.2 | 17.5 | 27.8% | 43.3% | 15.0% | $0.60 |
| 6 | **Qwen4-Max + Qoder** | **30.3** | [24.1, 36.9] | 44.0 | 14.2 | 24.0% | 39.2% | 12.5% | $3.96 |
| 7 | Kimi K3.1 Pro + Kimi Code | 30.2 | [24.2, 36.4] | 40.5 | 17.9 | 23.8% | 40.0% | 11.7% | $9.42 |
| 8 | HY4 + DSH | 27.9 | [21.9, 34.0] | 38.3 | 15.6 | 20.2% | 38.3% | 9.2% | $1.42 |
| 9 | GLM 5.4 + ZCode | 27.8 | [22.0, 33.8] | 40.3 | 13.0 | 24.2% | 40.8% | 10.0% | $10.66 |
| 10 | Coze 2.2 Turbo + TRAE | 27.4 | [22.0, 33.0] | 36.7 | 16.4 | 23.3% | 39.2% | 7.5% | $1.76 |
| 11 | Doubao Seed 2.2 Turbo + TRAE | 18.7 | [14.2, 23.8] | 27.4 | 8.5 | 14.8% | 30.0% | 4.2% | $1.31 |
| 12 | MiMo V2.6 Pro + MiMo Code | 12.9 | [9.2, 17.1] | 20.5 | 4.0 | 6.5% | 14.2% | 2.5% | $1.09 |
| 13 | Doubao Seed 2.1 Pro + TRAE | 12.4 | [8.8, 16.2] | 19.8 | 3.6 | 6.8% | 18.3% | 0.8% | $4.65 |

<p align="center">
  <img src="./assets/leaderboard-v1.1-zh.png" alt="DeltaScience v1.1 120 题联合综合榜单与跨期表现对比" width="96%" />
</p>

### 核心实证发现

1. **集体跨代跃升与稳定性瓶颈**：锁定同框架下，单代升级最高净增超 **+16 分**（`GLM 5.3 → 5.4` +16.4、`DeepSeek 1017 → 1214` +12.9、`Kimi K3.1 Pro → K3.2 Flash` +8.2、`Seed 2.1 → Coze 2.2` +15.0）。`GPT-6.3 Astra + Codex` 将 120 题五轮全过率（`pass⁵`）推至 **50.0%**；国产领跑 `Kimi K3.2 Flash` 的 `pass@5` 已追平 `GPT-6.2 Sol`（**51.7%**），但 `pass⁵` 为 **22.5%**，多次交付稳定性仍是追赶第一梯队的关键瓶颈。
2. **新题难度跃迁**：v1.1 大幅引入反演重建、未见输入程序泛化与多容器协同，全榜系统从 v1.0 到 v1.1 均出现 14.8–29.8 分落差，其中 **14 道 v1.1 前沿题目前仍处于全员零分状态**。
3. **学科冷热分化**：在 ANZSRC 2020 八大一级学科中，国产主力已在**数学科学**追近至 58–67 分、在**生物科学**由 `Kimi K3.2 Flash`（**39.5**）领跑全榜；而**地球科学**（10 题，13 套均值仅 **11.9 分**）与**化学/物理深水区**仍是最大挑战。
4. **提示词缓存重塑科研经济学**：真实多轮科研任务中提示词缓存命中率普遍达 **93.7%–99.4%**（`DeepSeek 1214` 达 99.4%），计入官方缓存折扣后单题中位费用较无缓存表价降低 **5–20 倍**（`DeepSeek 1214` 仅 **$0.60/题**，`Kimi K3.2 Flash` **$1.75/题**，`GPT-6.2 Sol` **$1.99/题**）。

<p align="center">
  <img src="./assets/stability-v1.1-zh.png" alt="跨代模型跃迁、执行框架效应与五轮稳态交付诊断" width="96%" />
</p>

<p align="center">
  <img src="./assets/discipline-heatmap-v1.1-zh.png" alt="120 题八大官方一级学科分维度表现热力图（ANZSRC 2020）" width="96%" />
</p>

<p align="center">
  <img src="./assets/cost-pareto-v1.1-zh.png" alt="DeltaScience 120 题单题中位 Token 与含缓存实际成本双轨前沿" width="96%" />
</p>

---

## 科学多模态榜单（首批任务：电镜颗粒分割 T1）

DeltaScience v1.1 正式上线**科学多模态榜单**，首批入驻**电镜颗粒分割（T1）**——包含 **400 张真实材料扫描电镜图**与逾 **14.5 万个专家标注颗粒**，以严格实例分割 `100×Mask AP50:95`、语义 `mIoU`、轮廓贴合度及不同颗粒密度下的召回率评估 7 款主流图像生成模型：

| 排名 | 图像模型 | 实例分割得分 (`100×AP50:95`) | 语义 `mIoU` | 轮廓贴合度 | 低密度 (≤100 颗) 召回 | 中密度 (101–999 颗) 召回 | 超密集 (≥1,000 颗) 召回 |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | **Nano-Banana-2.1** | **28.16** | 81.7 | 41.0% | 80.9% | 61.9% | 49.4% |
| 2 | **Nano-Banana-2** | **24.84** | 78.0 | 39.7% | 77.9% | 52.0% | 41.1% |
| 3 | **Qwen Image 3.0 Pro** | **22.61** | 73.8 | 37.3% | 80.9% | 58.0% | 34.2% |
| 4 | **Seedream 5.0 Pro** | **20.28** | 71.0 | 36.0% | 74.7% | 45.9% | 34.5% |
| 5 | GPT-Image-2.5-sunburst | 18.07 | 72.8 | 29.5% | 71.7% | 58.8% | 35.9% |
| 6 | GPT-Image-2.5-flare | 17.13 | 72.8 | 28.5% | 73.4% | 58.3% | 37.4% |
| 7 | GPT-Image-2 | 14.36 | 70.7 | 26.4% | 67.7% | 53.8% | 22.1% |

<p align="center">
  <img src="./assets/multimodal-t1-v1.1-zh.png" alt="DeltaScience 科学多模态榜单（电镜颗粒分割 T1）" width="96%" />
</p>

---

## 三层解耦治理与基础设施

DeltaScience 采用**标准制定、社区征题与算力执行三层解耦治理架构**：

1. **DeltaScience Benchmark（独立标准制定与版本发布主体）**：由**北京科学智能研究院**牵头，坚持非营利与学术中立原则，统筹科学验收标准、领域专家批次审题录用与固定版本发布。
2. **Playground（社区征题、竞赛与激励通道）**：承接全球科研与产业社区的任务投稿、常年出题竞赛（[play.bohrium.com/competition/science-pilot](https://play.bohrium.com/competition/science-pilot)）与社区激励。
3. **玻尔科学平台（Bohrium）**：提供算力资源与隔离沙箱评测执行环境，依托 **Flywheel**（不可变题包版本 `ID@vN`）、**EvalWheel**（峰值 12,375 沙箱并发调度）、**Wenyon**（全量产物与 Trace 不可变归档）与 **Trisol**（底层 GPU 算力与调用平台），将学术公信力与技术执行彻底分离。

<p align="center">
  <img src="./assets/sandbox-architecture-zh.png" alt="DeltaScience 父子三层物理隔离沙箱与底层基础设施协同架构" width="96%" />
</p>

---

## 联合共建机构

- 北京科学智能研究院（AI for Science Institute, Beijing）
- 深势科技（DP Technology）
- 北京大学（Peking University）
- 浙江大学（Zhejiang University）
- 东京大学（University of Tokyo）
- 剑桥大学（University of Cambridge）
- 中国科学院物理研究所（Institute of Physics, Chinese Academy of Sciences）
- 北京航空航天大学（Beihang University）
- 同济大学（Tongji University）
- 香港大学机械工程系（Department of Mechanical Engineering, The University of Hong Kong, Hong Kong, China）

---

## 合规与防污染声明

- **严禁训练与防污染**：任何机构或个人**不得将评测集题目（含本仓库开源代表题目、题面、参考方案与评分脚本）及其改写、翻译、变体用于训练、微调、蒸馏任何模型，或用于生成合成训练数据**；不得批量爬取、商业销售或用于营利活动。
- **榜单成绩理解边界**：榜单成绩反映特定模型在特定工具链（Harness）、参数配置、运行环境与时间点下的有限轮次评测结果；大模型输出具有随机性，结果不构成商业背书。

---

## 引用格式

如果在学术论文、技术报告或评测分析中引用 DeltaScience，请使用以下 BibTeX：

```bibtex
@misc{deltascience2026v1,
  title         = {DeltaScience: Benchmarking AI Agents on Real Scientific Problems},
  author        = {{DeltaScience Team}},
  year          = {2026},
  eprint        = {2611.35868},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  url           = {https://arxiv.org/abs/2611.35868}
}
```
