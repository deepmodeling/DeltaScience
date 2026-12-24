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
  <a href="https://deltascience.bohrium.com/report"><img src="https://img.shields.io/badge/Technical%20Report-DeltaScience%20v1.0-7C3AED?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Technical Report" /></a>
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

### Key Highlights of DeltaScience v1.0

- **65 Private Real-World Scientific Tasks**: Curated from frontline university research groups and industrial R&D teams across **7 discipline groups**, **35 subfields**, and **4 mutually exclusive task types**, with **29 tasks (44.6%)** spanning two or more discipline groups.
- **Rigorous 5-Trial Isolated Evaluation**: **11 versioned Model + Harness configurations** evaluated over **5 independent trials per task** (**3,575 official runs**; over 10,000 total sandbox runs including pre-checks and controlled re-evaluations), with per-task time limits ranging from **1h to 48h** (median **8h**).
- **CSTR Persistent Identifiers**: Every accepted DeltaScience task is assigned a globally unique, long-term citable **Common Science and Technology Resource (CSTR)** persistent identifier operated by the Computer Network Information Center (CNIC), Chinese Academy of Sciences under China's national standard *Science and Technology Resource Identifier*.
- **Dual-Track Continuous Evolution**: Released versions (such as `v1.0`) remain version-locked (`ID@vN`) so teams can retest improvements on the exact same task set to measure genuine scientific increment $\delta$, while new tasks are admitted through monthly versioned releases and saturated tasks are progressively open-sourced to the community.

---

## Official Evaluation Platform & Resources

| Resource | Link | Description |
| :--- | :--- | :--- |
| **Official Platform & Leaderboard** | [https://deltascience.bohrium.com/](https://deltascience.bohrium.com/) | Live v1.0 leaderboard, per-discipline breakdowns, public exemplar tasks, and evaluation registration |
| **Technical Report (v1.0)** | [https://deltascience.bohrium.com/report](https://deltascience.bohrium.com/report) | Full DeltaScience v1.0 Technical Report, interactive reader, methodology, and empirical findings |
| **Year-Round Task Authoring Competition** | [https://play.bohrium.com/competition/science-pilot](https://play.bohrium.com/competition/science-pilot) | Submit real scientific problems for batch domain-expert review, CSTR attribution, collective authorship, and community incentives |
| **Open-Source Task Repository** | [https://github.com/deepmodeling/DeltaScience](https://github.com/deepmodeling/DeltaScience) | Open-source representative Harbor task packages, specifications, and verification contracts |
| **Official Contact** | [deltascience@aisi.ac.cn](mailto:deltascience@aisi.ac.cn) | Evaluation onboarding for Model + Harness teams, institutional collaboration, and community inquiries |

---

## Open-Source Representative Tasks (15 Tasks)

To prevent data contamination, the full 65-task v1.0 benchmark stays private during its active evaluation window. In this repository, we open-source **15 representative high-quality tasks** organized under single-level **ANZSRC 2020** primary discipline directories (`tasks/<discipline>/<CSTR>/`) so researchers and task authors can inspect the Harbor task format, scientific acceptance rubrics, and containerized verification pipeline.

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

## DeltaScience v1.0 Leaderboard & Key Findings

All 11 versioned **Model + Harness** configurations were evaluated across all **65 private tasks × 5 independent trials** (**3,575 runs**). Task scores are averaged over the 5 trials and then macro-averaged equally across all 65 tasks, with 95% confidence intervals computed via 5,000 paired task-level bootstrap resamples. Timeouts, refusals, and harness errors are scored as 0.

| Rank | Model + Harness | Mean Score | 95% CI | pass@1 | pass@5 | pass⁵ | Median Time |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **GPT-6.2 Astra + Codex** | **61.3** | [51.3, 70.6] | 55.7% | 60.0% | 49.2% | 42m |
| 2 | **GPT-6.2 Sol + Codex** | **56.0** | [46.8, 65.1] | 46.2% | 53.8% | 36.9% | 35m |
| 3 | **Qwen4-Max + Qoder** | **44.0** | [35.1, 52.8] | 33.2% | 49.2% | 20.0% | 176m |
| 4 | **Kimi K3.1 Pro + Kimi Code** | **40.5** | [32.1, 48.8] | 29.5% | 50.8% | 15.4% | 150m |
| 5 | **HY4 + DSH** | **38.3** | [30.0, 46.9] | 24.3% | 44.6% | 10.8% | 148m |
| 6 | DeepSeek V4.1 Flash 1017 + DSH | 32.3 | [25.1, 39.9] | 17.8% | 40.0% | 4.6% | 191m |
| 7 | HY4 + CodeBuddy | 27.3 | [20.5, 34.8] | 15.1% | 29.2% | 4.6% | 172m |
| 8 | GLM 5.3 + ZCode | 23.9 | [17.5, 30.5] | 15.4% | 36.9% | 3.1% | 300m |
| 9 | HY4 Flash + CodeBuddy | 22.2 | [16.5, 28.4] | 9.8% | 21.5% | 1.5% | 114m |
| 10 | MiMo V2.6 Pro + MiMo Code | 20.5 | [14.2, 27.1] | 9.2% | 16.9% | 4.6% | 159m |
| 11 | Doubao Seed 2.1 Pro + TRAE | 19.8 | [14.1, 26.1] | 10.8% | 24.6% | 1.5% | 300m |

<p align="center">
  <img src="./assets/leaderboard-v1.0.png" alt="DeltaScience v1.0 Leaderboard" width="90%" />
</p>

### Empirical Takeaways

1. **Significant Headroom Remains**: Even the #1 system (`GPT-6.2 Astra + Codex`, 61.3) leaves nearly 40% headroom across all 65 tasks (`pass⁵` = 49.2%), and **6 frontier tasks remain universally unsolved (0 across all 11 systems)**.
2. **Harness Engineering Is Critical**: In controlled same-model comparisons on `HY4`, switching the harness from `CodeBuddy` to `DSH` yields **+11.0 points** (95% CI `[+6.7, +15.4]`, 42/10 win-loss)—exceeding the paired deltas observed when swapping base models within a fixed harness (`+6.0` on `DSH`, `+5.1` on `CodeBuddy`).
3. **Reliability Gap (`pass@5` vs. `pass⁵`)**: Under the per-task scientific acceptance criterion (0/1), **61.1%** of all task × system cells never pass in 5 trials and only **13.8%** pass all 5 trials consistently.
4. **Domain & Task-Type Specialization**: `Qwen4-Max + Qoder` leads **Tool-Use & Planning** (41.8 vs. 34.5–36.4 for GPT-6.2), while the Best-of-11 Oracle reaches **69.6** (+8.4 over #1).
5. **Code Execution ≠ Scientific Validity**: Among all zero-score trajectories, **68.4%** executed code cleanly without runtime errors yet failed physical, numerical, or domain acceptance criteria; top-tier systems converge within 35–42 minutes median runtime, whereas long-running trial-and-error loops lead to high timeout rates (32.3%–37.5%).

<p align="center">
  <img src="./assets/discipline-network.png" alt="DeltaScience v1.0 Interdisciplinary Graph" width="44%" />
  &nbsp;&nbsp;
  <img src="./assets/discipline-heatmap.png" alt="DeltaScience v1.0 Discipline Heatmap" width="52%" />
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
