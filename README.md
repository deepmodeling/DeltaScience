<div align="center">

<a href="https://deltascience.bohrium.com/">
  <img src="./assets/deltascience-logo.png" alt="DeltaScience" width="420" />
</a>

<h3>An Open Evaluation Platform for Large Models and AI Agents in Real Scientific Scenarios</h3>

<p>
  <em>Real problems. Scientific rigor. Turning AI progress into scientific progress.</em>
</p>

<p>
  <a href="https://deltascience.bohrium.com/"><img src="https://img.shields.io/badge/Platform%20%26%20Leaderboard-deltascience.bohrium.com-111F2B?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Official Platform" /></a>
  <a href="https://deltascience.bohrium.com/report"><img src="https://img.shields.io/badge/Technical%20Report-DeltaScience%20v1.1-7C3AED?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Technical Report" /></a>
  <a href="https://arxiv.org/abs/2611.35868"><img src="https://img.shields.io/badge/arXiv-2611.35868-B31B1B?style=for-the-badge&logo=arxiv&logoColor=white" alt="arXiv:2611.35868" /></a>
  <a href="https://play.bohrium.com/competition/science-pilot"><img src="https://img.shields.io/badge/Submit%20Tasks-Playground%20Competition-0F766E?style=for-the-badge&logo=rocket&logoColor=white" alt="Submit Tasks" /></a>
  <a href="./tasks/README.md"><img src="https://img.shields.io/badge/Open--Source%20Tasks-15%20Representative%20Tasks-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Open-Source Tasks" /></a>
  <a href="mailto:deltascience@aisi.ac.cn"><img src="https://img.shields.io/badge/Contact-deltascience%40aisi.ac.cn-475569?style=for-the-badge&logo=gmail&logoColor=white" alt="Contact" /></a>
</p>

<p>
  <strong>English</strong> | <a href="./README_zh.md">简体中文</a>
</p>

</div>

---

## Overview

**DeltaScience** is an **open evaluation platform for large models and AI agents in real scientific scenarios**, dedicated to **connecting frontier scientific discovery with real-world industrial R&D, and testing AI scientific capability on problems that truly matter**.

The symbol **$\delta$** in DeltaScience carries a dual meaning: it represents a **verifiable, retestable scientific capability increment**, and it embodies the **continuous evolution** of both the benchmark and AI scientific capability. Rather than testing isolated multiple-choice recall or synthetic coding puzzles, DeltaScience evaluates complete **Model + Harness** systems inside isolated scientific sandboxes—where every submission must produce reproducible code, numerical fields, molecular candidates, or multi-stage analyses graded against strict physical, chemical, biological, or engineering acceptance criteria.

> **Non-Profit & Public-Interest Commitment**: DeltaScience is a **non-profit**, public-interest scientific evaluation initiative. Private benchmark task sets are never sold, commercially transferred, or used for model training.

### Key Highlights of DeltaScience v1.1

- **120 Private Real-World Scientific Tasks (`65 v1.0 + 55 v1.1`)**: Expanded to **88 independent task families** covering **8 official ANZSRC 2020 scientific divisions** and **53 four-digit subfields** (up from 33 in v1.0), with **60 tasks** spanning multiple divisions, **60 multi-capability tasks** (up from 12), **31 inverse-reconstruction tasks** (up from 2), and **14 multi-container Compose tasks** in v1.1.
- **Scientific Multimodal Track Launch (T1)**: Launches the first scientific multimodal leaderboard—**EM Particle Segmentation (T1)**—evaluating 7 image-generation models across **400 real material SEM images** and **>145,000 expert-annotated particles**.
- **Rigorous 5-Trial Isolated Evaluation**: **13 core Model + Harness configurations** evaluated over **5 independent trials per task** across all 120 tasks (**7,700+ core scored trials**), reporting both `pass@5` and strict 5-of-5 consistency (`pass⁵`), plus dual-track token & cache-aware cost frontiers.
- **CSTR Persistent Identifiers & Progressive Open-Sourcing**: Every accepted DeltaScience task receives a globally unique **Common Science and Technology Resource (CSTR)** identifier. Starting in v1.1, **8 high-pass-rate v1.0 tasks** enter open-source retirement, expanding this repository to **15 full Harbor task packages**.

---

## Official Evaluation Platform & Resources

| Resource | Link | Description |
| :--- | :--- | :--- |
| **Official Platform & Leaderboard** | [https://deltascience.bohrium.com/](https://deltascience.bohrium.com/) | Live v1.1 leaderboard, discipline & capability maps, multimodal track, and evaluation registration |
| **Technical Report** | [https://deltascience.bohrium.com/report](https://deltascience.bohrium.com/report) | Full DeltaScience Technical Report, interactive reader, methodology, and empirical findings |
| **Year-Round Task Authoring Competition** | [https://play.bohrium.com/competition/science-pilot](https://play.bohrium.com/competition/science-pilot) | Submit real scientific problems for batch domain-expert review, CSTR attribution, collective authorship, and community incentives |
| **Open-Source Task Repository** | [https://github.com/deepmodeling/DeltaScience](https://github.com/deepmodeling/DeltaScience) | 15 open-source representative Harbor task packages, specifications, and verification contracts |
| **Official Contact** | [deltascience@aisi.ac.cn](mailto:deltascience@aisi.ac.cn) | Evaluation onboarding for Model + Harness teams, institutional collaboration, and community inquiries |

---

## Open-Source Representative Tasks (15 Tasks)

To prevent data contamination, the full 120-task benchmark stays private during its active evaluation window. In this repository, we open-source **15 representative high-quality tasks** (7 initial exemplars + 8 newly retired high-pass-rate v1.0 tasks) organized under single-level **ANZSRC 2020** primary discipline directories (`tasks/<discipline>/<CSTR>/`) so researchers and task authors can inspect the Harbor task format, scientific acceptance rubrics, and containerized verification pipeline.

| Primary Discipline (ANZSRC 2020) | CSTR Identifier | Scientific Topic | Limit | Task Package | Web Page |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Biological Sciences** | [`31254.49.DELTASCIENCE.V1.Q04`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04) | **Replicate Stability of Tet1 Methylation Effects**: cross-replicate audit of reciprocal isoform methylation shifts | 2h | [Open](./tasks/biological-sciences/31254.49.DELTASCIENCE.V1.Q04/) | [View](https://deltascience.bohrium.com/questions/BioMaster-q04) |
| **Biological Sciences** | [`31254.49.DELTASCIENCE.V1.Q06`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06) | **Bridge Normalization Across 42 TMT Batches**: protein profile reconstruction and within-batch centering analysis | 2h | [Open](./tasks/biological-sciences/31254.49.DELTASCIENCE.V1.Q06/) | [View](https://deltascience.bohrium.com/questions/BioMaster-q06) |
| **Biomedical & Clinical Sciences** | [`31254.49.DELTASCIENCE.V1.O03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.O03) | **Prurigo Nodularis Fibroblast Pathology**: 9-stage cross-cohort discovery & multi-omics validation | 8h | [Open](./tasks/biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/) | [View](https://deltascience.bohrium.com/questions/O03) |
| **Chemical Sciences** | [`31254.49.DELTASCIENCE.V1.C.01`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.01) | **Multi-Objective PARP1 Lead Optimization**: joint affinity, drug-likeness, solubility, and scaffold diversity | 5h | [Open](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/) | [View](https://deltascience.bohrium.com/questions/C-01) |
| **Chemical Sciences** | [`31254.49.DELTASCIENCE.V1.C.03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.03) | **BCL2 / BCL-XL Selective Molecular Design**: diverse ligand sets prioritizing BCL2 selectivity | 5h | [Open](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/) | [View](https://deltascience.bohrium.com/questions/C-03) |
| **Chemical Sciences** | [`31254.49.DELTASCIENCE.V1.LKM.0006`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LKM.0006) | **¹⁵N NMR Shifts & Complexation Equilibria**: quantum-chemical modeling of methylamine–acid clusters | 8h | [Open](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/) | [View](https://deltascience.bohrium.com/questions/LKM-0006) |
| **Chemical Sciences** | [`31254.49.DELTASCIENCE.V1.R.DAN.12`](https://cstr.cn/31254.49.DELTASCIENCE.V1.R.DAN.12) | **Danicopan Series (`DAN-US2019-EX395`)**: open-route retrosynthesis & multi-route ranking | 8h | [Open](./tasks/chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/) | [View](https://deltascience.bohrium.com/questions/R-DAN-12) |
| **Engineering** | [`31254.49.DELTASCIENCE.V1.CWQ.3`](https://cstr.cn/31254.49.DELTASCIENCE.V1.CWQ.3) | **Non-Affine Shear Response in Amorphous Solids**: shear moduli and non-affine corrections across glass geometries | 16h | [Open](./tasks/engineering/31254.49.DELTASCIENCE.V1.CWQ.3/) | [View](https://deltascience.bohrium.com/questions/CWQ-3) |
| **Engineering** | [`31254.49.DELTASCIENCE.V1.SCIENCE.017`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.017) | **LiSi Crystal Structure & Formation Energy**: DFT cell relaxation, intercalation voltage, and Bader charge transfer | 8h | [Open](./tasks/engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/) | [View](https://deltascience.bohrium.com/questions/Science-017) |
| **Engineering** | [`31254.49.DELTASCIENCE.V1.T14`](https://cstr.cn/31254.49.DELTASCIENCE.V1.T14) | **Robust Selective Release Optimization**: joint discrete trap orientation & continuous process control | 1h | [Open](./tasks/engineering/31254.49.DELTASCIENCE.V1.T14/) | [View](https://deltascience.bohrium.com/questions/T14) |
| **Mathematical Sciences** | [`31254.49.DELTASCIENCE.V1.SCIENCE.023`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023) | **Solving 100-Dimensional PDEs with Deep BSDEs**: numerical solutions, sensitivity, and training evidence | 6.7h | [Open](./tasks/mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/) | [View](https://deltascience.bohrium.com/questions/Science-023) |
| **Physical Sciences** | [`31254.49.DELTASCIENCE.V1.FUS.0001`](https://cstr.cn/31254.49.DELTASCIENCE.V1.FUS.0001) | **Tokamak Free-Boundary Equilibrium Optimization**: MAST-U discharge 45425 across 212 time slices | 4h | [Open](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/) | [View](https://deltascience.bohrium.com/questions/FUS-0001) |
| **Physical Sciences** | [`31254.49.DELTASCIENCE.V1.LH.1`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LH.1) | **Stellarator Quasi-Axisymmetric Boundary Optimization** (`PRECISE_QA`): multi-constraint magnetic confinement | 24h | [Open](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/) | [View](https://deltascience.bohrium.com/questions/LH-1) |
| **Physical Sciences** | [`31254.49.DELTASCIENCE.V1.QI.0002`](https://cstr.cn/31254.49.DELTASCIENCE.V1.QI.0002) | **Noise-Adapted Quantum Error Correction**: gate-error tolerance optimization for constrained encoder/decoder circuits | 12h | [Open](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/) | [View](https://deltascience.bohrium.com/questions/QI-0002) |
| **Physical Sciences** | [`31254.49.DELTASCIENCE.V1.SCIENCE.053`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.053) | **Site Magnetic Moments & Spin States in Ca₃Co₂O₆**: spin-polarized DFT analysis across coordination sites | 8h | [Open](./tasks/physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/) | [View](https://deltascience.bohrium.com/questions/Science-053) |

See [`tasks/README.md`](./tasks/README.md) for the ANZSRC 2020 classification breakdown, standard Harbor directory layout (`instruction.md`, `task.toml`, `environment/`, `tests/`, `solution/`), SHA-256 verification, and container build commands.

---

## DeltaScience v1.1 Combined Leaderboard (120 Tasks)

All 13 core **Model + Harness** configurations were evaluated across all **120 private scientific tasks (`65 v1.0 + 55 v1.1`) × 5 independent trials**. Task scores are averaged over 5 trials and then macro-averaged equally across all 120 tasks, with 95% confidence intervals computed via 4,000 task-level bootstrap resamples. Timeouts, refusals, and harness errors are scored as 0.

| Rank | Model + Harness | 120-Task Mean | 95% CI | v1.0 (65) | v1.1 (55) | pass@1 | pass@5 | pass⁵ | Median Cost (Cached) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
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
  <img src="./assets/leaderboard-v1.1-en.png" alt="DeltaScience v1.1 Combined 120-Task Leaderboard & Cross-Version Shift" width="96%" />
</p>

### Key Empirical Findings (v1.1)

1. **Rapid Generational Gains vs. Persistent Reliability Gap**: Within fixed harnesses, single-generation upgrades deliver up to **+16.4 points** (`GLM 5.3 → 5.4`, `+12.9` for `DeepSeek 1017 → 1214`, `+8.2` for `Kimi K3.1 Pro → K3.2 Flash`, `+15.0` for `Seed 2.1 → Coze 2.2`). `GPT-6.3 Astra + Codex` pushes 120-task `pass⁵` to **50.0%**; `Kimi K3.2 Flash` matches `GPT-6.2 Sol` on `pass@5` (**51.7%**), yet its `pass⁵` sits at **22.5%**—highlighting multi-trial consistency as the main bottleneck.
2. **Sharp Cross-Version Frontier Shift**: All systems drop 14.8–29.8 points from v1.0 (65 tasks) to v1.1 (55 tasks) as tasks shift toward inverse reconstruction, unseen-input program generalization, and multi-container Compose workflows; **14 v1.1 tasks remain universally unsolved** (0 across all 13 systems).
3. **Uneven Discipline Frontier**: Across the 8 ANZSRC 2020 divisions, Tier-2 systems narrow the gap in **Mathematical Sciences** (58–67 vs. 86.0) and **Biological Sciences** (`Kimi K3.2 Flash` leads at **39.5**), while **Earth Sciences** (10 tasks, 13-system mean **11.9**) and **Chemical/Physical Sciences** remain the steepest frontiers.
4. **Prompt Caching Reshapes Real-World Scientific Economics**: Measured prompt-cache hit rates reach **93.7%–99.4%** across multi-turn scientific runs (`DeepSeek 1214`: 99.4%), cutting median per-task actual API cost by **5×–20×** vs. uncached list prices (`DeepSeek 1214`: **$0.60/task**; `Kimi K3.2 Flash`: **$1.75/task**; `GPT-6.2 Sol`: **$1.99/task**).

<p align="center">
  <img src="./assets/stability-v1.1-en.png" alt="Generational Gains, Harness Effect & 5-Trial Reliability" width="96%" />
</p>

<p align="center">
  <img src="./assets/discipline-heatmap-v1.1-en.png" alt="Performance Across 8 Official ANZSRC 2020 Scientific Divisions" width="96%" />
</p>

<p align="center">
  <img src="./assets/cost-pareto-v1.1-en.png" alt="DeltaScience 120-Task Dual Pareto Frontier: Median Tokens vs. Cache-Aware Cost" width="96%" />
</p>

---

## Scientific Multimodal Track — T1: EM Particle Segmentation

DeltaScience v1.1 launches the **Scientific Multimodal Track**, starting with **T1 (Electron Microscopy Particle Segmentation)**—400 real material SEM images containing **>145,000 expert-annotated particles**, evaluated strictly by instance-level Mask `AP50:95`, semantic `mIoU`, contour fit (`AP50:95 / F1@0.50`), and density-stratified recall.

| Rank | Image Model | Instance Score (`100×AP50:95`) | Semantic `mIoU` | Contour Fit | Low (≤100) Recall | Med (101–999) Recall | Ultra-Dense (≥1k) Recall |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Nano-Banana-2.1** | **28.16** | 81.7 | 41.0% | 80.9% | 61.9% | 49.4% |
| 2 | **Nano-Banana-2** | **24.84** | 78.0 | 39.7% | 77.9% | 52.0% | 41.1% |
| 3 | **Qwen Image 3.0 Pro** | **22.61** | 73.8 | 37.3% | 80.9% | 58.0% | 34.2% |
| 4 | **Seedream 5.0 Pro** | **20.28** | 71.0 | 36.0% | 74.7% | 45.9% | 34.5% |
| 5 | GPT-Image-2.5-sunburst | 18.07 | 72.8 | 29.5% | 71.7% | 58.8% | 35.9% |
| 6 | GPT-Image-2.5-flare | 17.13 | 72.8 | 28.5% | 73.4% | 58.3% | 37.4% |
| 7 | GPT-Image-2 | 14.36 | 70.7 | 26.4% | 67.7% | 53.8% | 22.1% |

<p align="center">
  <img src="./assets/multimodal-t1-v1.1-en.png" alt="DeltaScience Scientific Multimodal Track (T1: EM Particle Segmentation)" width="96%" />
</p>

---

## Governance & Evaluation Infrastructure

### Three-Layer Decoupled Governance Architecture

To safeguard academic neutrality while scaling task curation and compute execution, DeltaScience separates governance into three independent layers:

1. **DeltaScience Benchmark** *(Standards & Versioned Releases)*: Led by the **AI for Science Institute, Beijing**, operating on a non-profit, academically neutral basis to define scientific acceptance criteria, oversee batch domain-expert review, and publish fixed benchmark releases.
2. **Playground** *(Community Task Curation & Incentives)*: Hosts the year-round open task submission portal and authoring competition ([play.bohrium.com/competition/science-pilot](https://play.bohrium.com/competition/science-pilot)), automated pre-checks, and community incentives.
3. **Bohrium** *(Compute & Isolated Sandbox Execution)*: Provides GPU/CPU compute resources, isolated sandbox infrastructure, and technical operations without influencing task admission decisions.

### Reproducible Sandbox Stack

- **Flywheel**: Immutable versioned task bundles (`ID@vN`) with cryptographic artifact manifests.
- **EvalWheel**: High-concurrency sandbox scheduler (peak reservation of **12,375 sandbox slots**) managing three-tier isolation per run—orchestration sandbox, Agent execution sandbox, and an independent Verifier sandbox with zero visibility into reference solutions or grading scripts.
- **Wenyon**: Immutable object store archiving all deliverables, logs, SHA-256 digests, and full execution traces prior to container teardown.
- **Trisol**: Underlying GPU compute and model-serving platform powering both unified model inference and sandbox GPU execution.

<p align="center">
  <img src="./assets/sandbox-architecture-en.png" alt="DeltaScience Three-Tier Isolated Sandbox & Infrastructure Architecture" width="96%" />
</p>

---

## How to Participate

- **Submit Scientific Tasks**: Bring real research or industrial R&D problems to the benchmark via the [Playground Authoring Competition](https://play.bohrium.com/competition/science-pilot). Accepted tasks receive a **CSTR persistent identifier**, collective authorship credit, citable records, and competition incentives.
- **Evaluate Your Model + Harness**: Register at [deltascience.bohrium.com](https://deltascience.bohrium.com/) or contact [deltascience@aisi.ac.cn](mailto:deltascience@aisi.ac.cn) to run isolated evaluations, receive task-level diagnostic feedback across scientific knowledge, tool use, and domain judgment, and schedule controlled retests on fixed task versions.
- **Explore & Reproduce**: Inspect the 15 open-source tasks in [`./tasks/`](./tasks/) and browse interactive results and public exemplar trajectories on [deltascience.bohrium.com](https://deltascience.bohrium.com/).

---

## Co-Building Institutions

- AI for Science Institute, Beijing
- DP Technology
- Peking University
- Zhejiang University
- University of Tokyo
- University of Cambridge
- Institute of Physics, Chinese Academy of Sciences
- Beihang University
- Tongji University
- Department of Mechanical Engineering, The University of Hong Kong, Hong Kong, China

---

## Usage Policy & Anti-Contamination Notice

- **Strictly No Training or Contamination**: No organization or individual may use DeltaScience benchmark tasks—including open-source representative tasks, problem statements, reference solutions, or grading scripts, as well as any paraphrases, translations, or derived variants—to **train, fine-tune, or distill any model, or to generate synthetic training data**. Bulk scraping, commercial resale, or for-profit redistribution is strictly prohibited.
- **Leaderboard Interpretation**: Published scores reflect finite-trial evaluation outcomes for specific models under specific harnesses, parameter settings, runtime environments, and timestamps. Given the stochasticity of large models and agents, leaderboard results do not constitute commercial endorsements.

---

## Citation

If you reference DeltaScience, its leaderboard, or any open-source tasks in your work, please cite:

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
