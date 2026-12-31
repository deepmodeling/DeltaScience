# DeltaScience v1.1 Open-Source Representative Tasks

<p>
  <strong>English</strong> | <a href="./README_zh.md">简体中文</a> · <a href="../README.md">← Back to DeltaScience</a>
</p>

To preserve evaluation integrity and prevent data contamination, the full **120-task DeltaScience v1.1** private benchmark (`65 v1.0 + 55 v1.1`) remains non-public during its active evaluation cycle. To support community transparency, reproducibility, and task-authoring onboarding, we open-source **15 representative high-quality tasks** (7 initial exemplars + 8 newly retired high-pass-rate v1.0 tasks) spanning the core scientific domains of DeltaScience.

Every accepted DeltaScience task is assigned a globally unique, persistent **Common Science and Technology Resource (CSTR)** identifier operated by the Computer Network Information Center (CNIC), Chinese Academy of Sciences under China's national standard *Science and Technology Resource Identifier*. Task directories use their full registered CSTR identifiers grouped into a single-level **ANZSRC 2020** primary discipline hierarchy (`tasks/<discipline>/<CSTR>/`). Task ordering has no bearing on difficulty.

---

## Task Directory by ANZSRC 2020 Primary Discipline

Interdisciplinary tasks are placed under their primary ANZSRC 2020 division; all applicable primary and secondary ANZSRC 2020 codes are recorded below and in each task's `task.toml` `[metadata]` section (`anzsrc_primary`, `anzsrc_divisions`, `anzsrc_codes`).

### Biological Sciences (`biological-sciences/`, 2 tasks)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.Q04`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04) | Replicate stability of Tet1 methylation effects | `3102`, `3105` | 7,200 s / 1,800 s | [EN](./biological-sciences/31254.49.DELTASCIENCE.V1.Q04/README.md) · [ZH](./biological-sciences/31254.49.DELTASCIENCE.V1.Q04/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.Q06`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06) | Bridge normalization across 42 TMT batches | `3101`, `4905` | 7,200 s / 1,800 s | [EN](./biological-sciences/31254.49.DELTASCIENCE.V1.Q06/README.md) · [ZH](./biological-sciences/31254.49.DELTASCIENCE.V1.Q06/README_zh.md) |

### Biomedical and Clinical Sciences (`biomedical-and-clinical-sciences/`, 1 task)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.O03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.O03) | Cross-cohort discovery & multi-omics validation of pathological fibroblast states in prurigo nodularis | `3204`, `3102` | 28,800 s / 7,200 s | [EN](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/README.md) · [ZH](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/README_zh.md) |

### Chemical Sciences (`chemical-sciences/`, 4 tasks)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.C.01`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.01) | Multi-objective PARP1 lead optimization | `3404`, `3214` | 18,000 s / 86,400 s | [EN](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/README.md) · [ZH](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.C.03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.03) | BCL2 / BCL-XL selective molecular design | `3404`, `3214` | 18,000 s / 86,400 s | [EN](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/README.md) · [ZH](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.LKM.0006`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LKM.0006) | ¹⁵N NMR shifts and complexation equilibria | `3406`, `3407` | 28,800 s / 600 s | [EN](./chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/README.md) · [ZH](./chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.R.DAN.12`](https://cstr.cn/31254.49.DELTASCIENCE.V1.R.DAN.12) | Danicopan series (`DAN-US2019-EX395`): open-route retrosynthesis & multi-route ranking | `3405` | 28,800 s / 28,800 s | [EN](./chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/README.md) · [ZH](./chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/README_zh.md) |

### Engineering (`engineering/`, 3 tasks)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.CWQ.3`](https://cstr.cn/31254.49.DELTASCIENCE.V1.CWQ.3) | Non-affine shear response in amorphous solids | `4016`, `5104` | 57,600 s / 600 s | [EN](./engineering/31254.49.DELTASCIENCE.V1.CWQ.3/README.md) · [ZH](./engineering/31254.49.DELTASCIENCE.V1.CWQ.3/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.017`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.017) | LiSi crystal structure and formation energy | `4016`, `3403` | 28,800 s / 600 s | [EN](./engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/README.md) · [ZH](./engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.T14`](https://cstr.cn/31254.49.DELTASCIENCE.V1.T14) | Joint optimization of trap orientation & process control for robust selective release | `4016`, `5104` | 3,600 s / 120 s | [EN](./engineering/31254.49.DELTASCIENCE.V1.T14/README.md) · [ZH](./engineering/31254.49.DELTASCIENCE.V1.T14/README_zh.md) |

### Mathematical Sciences (`mathematical-sciences/`, 1 task)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.023`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023) | Solving 100-dimensional PDEs with deep BSDEs | `4901`, `4903`, `4611` | 24,000 s / 1,800 s | [EN](./mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/README.md) · [ZH](./mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/README_zh.md) |

### Physical Sciences (`physical-sciences/`, 4 tasks)

| CSTR Identifier | Scientific Topic | ANZSRC 2020 Codes | Solver / Verifier | README |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.FUS.0001`](https://cstr.cn/31254.49.DELTASCIENCE.V1.FUS.0001) | Tokamak free-boundary equilibrium optimization (MAST-U discharge 45425) | `5106`, `4903` | 14,400 s / 43,200 s | [EN](./physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/README.md) · [ZH](./physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.LH.1`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LH.1) | Stellarator quasi-axisymmetric boundary optimization (`PRECISE_QA`) | `5106` | 86,400 s / 43,200 s | [EN](./physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/README.md) · [ZH](./physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.QI.0002`](https://cstr.cn/31254.49.DELTASCIENCE.V1.QI.0002) | Noise-adapted quantum error correction & gate-error tolerance optimization | `5108`, `4613` | 43,200 s / 3,600 s | [EN](./physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/README.md) · [ZH](./physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.053`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.053) | Site magnetic moments and spin states in Ca₃Co₂O₆ | `5104`, `4016` | 28,800 s / 600 s | [EN](./physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/README.md) · [ZH](./physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/README_zh.md) |

---

## Standard Harbor Task Structure

Each task directory follows a reproducible Harbor `schema_version = "1.4"` containerized layout:

```text
tasks/
├── README.md
├── README_zh.md
├── SHA256SUMS                    # Repository-wide SHA-256 checksums for all files under tasks/
└── <primary-discipline>/
    └── <CSTR>/
        ├── ASSET_HASHES.json     # Per-task SHA-256 manifest covering all files except itself
        ├── README.md             # English task overview, metadata, CSTR, and verification summary
        ├── README_zh.md          # Chinese task overview
        ├── instruction.md        # Problem statement, scientific constraints, and deliverable contract
        ├── task.toml             # Resource limits (CPU/RAM/GPU), timeouts, and ANZSRC metadata
        ├── scoring.json          # (Where applicable) Continuous scoring specification
        ├── environment/          # Dockerfile (and compose where applicable) plus pinned dependencies/inputs
        ├── tests/                # Independent verifier scripts and quantitative acceptance rubrics
        └── solution/             # (Where applicable) Reference verification harness (isolated from agents)
```

---

## Build and Verify

From the `tasks/` directory, verify all SHA-256 checksums and build any task on `linux/amd64` (or compatible emulation). All base and prebuilt container images are digest-pinned in the public `registry.dp.tech/public` registry.

```sh
cd tasks
shasum -a 256 -c SHA256SUMS

# Example: build solver and separate verifier images for Q04
task_dir="biological-sciences/31254.49.DELTASCIENCE.V1.Q04"
name="31254.49.deltascience.v1.q04"
docker build --platform linux/amd64 -t "deltascience/$name:agent" "$task_dir/environment"
docker build --platform linux/amd64 -t "deltascience/$name:verifier" "$task_dir/tests"
```

### Execution Notes

- Use a Harbor runner that supports `schema_version = "1.4"`.
- **Separate verification (12 tasks)**: Build both `environment/` and `tests/` in separate contexts; transfer only the artifacts declared in `task.toml` to the exact same absolute paths in the verifier container, disable verifier networking, and execute `/tests/test.sh`. Keep `tests/`, `solution/`, reference data, and verifier logs strictly outside the solver container.
- **Shared environment (`CWQ.3`, `T14`)**: Build `environment/Dockerfile`; after solving, the runner stages `tests/` at `/tests` and executes `/tests/test.sh`.
- **Multi-container service (`R.DAN.12`)**: Orchestrated via `environment/docker-compose.yaml` with an isolated grader sidecar (`pkscience-r-dan-12-isolated-grader`).
- **Large external public datasets (`O03`)**: The 95 prepared input files (~1.46 GB, exceeding GitHub's 100 MB per-file repository limit) are hosted as an official asset (`31254.49.DELTASCIENCE.V1.O03-inputs.tar`) on the [`v1.1` GitHub Release](https://github.com/deepmodeling/DeltaScience/releases/tag/v1.1); see [`biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/environment/inputs/README.md`](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/environment/inputs/README.md) for download, SHA-256 verification, and extraction commands.
- Keep the original notices and citations on scientific data and third-party assets intact.

---

## Anti-Contamination & Usage Policy

> **IMPORTANT**: No organization or individual may use DeltaScience tasks—including these open-source representative tasks, instructions, reference solutions, or grading scripts, as well as any paraphrases, translations, or derived variants—for **model training, fine-tuning, distillation, or generating synthetic training data**. Commercial resale or bulk scraping is strictly prohibited.
