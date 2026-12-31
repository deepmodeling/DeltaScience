# DeltaScience v1.1 开源代表题目目录

<p>
  <a href="./README.md">English</a> | <strong>简体中文</strong> · <a href="../README_zh.md">← 返回 DeltaScience 主页</a>
</p>

为防止数据污染、维护评测公信力，**DeltaScience v1.1** 的全部 **120 道非公开任务**（`65 题 v1.0 + 55 题 v1.1`）在活跃期内保持非公开。同时，为便于科研与产业社区了解标准 Harbor 题包结构、独立评分器设计与科学验收口径，我们开源 **15 道覆盖各核心学科领域的高质量代表题目**（首批 7 道代表题 + 本期退役开源 8 道高通过率 v1.0 老题）。

DeltaScience 为所有入选题目提供**中国科技资源标识（CSTR）**——由中国科学院计算机网络信息中心建设运营，根据国家标准《科技资源标识》建立的科技资源统一标识体系，为各类科技资源提供全球唯一、长期有效的标识，实现科技资源全球范围快速定位与获取。每道题使用完整注册 CSTR 作为目录名，并按 **ANZSRC 2020** 一级学科分目录存放（`tasks/<一级学科>/<完整 CSTR>/`）；编号顺序与难度无关。

---

## 按 ANZSRC 2020 一级学科浏览题目

跨学科题目按第一主学科归入对应一级目录，同时在下表及各题 `task.toml` 的 `[metadata]` 中完整保留所有主/次一级与二级学科代码（`anzsrc_primary`、`anzsrc_divisions`、`anzsrc_codes`）。

### 生物科学（`biological-sciences/`，2 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.Q04`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04) | Tet1 亚型甲基化互反效应的重复一致性 | `3102`、`3105` | 7,200 秒 / 1,800 秒 | [英文](./biological-sciences/31254.49.DELTASCIENCE.V1.Q04/README.md) · [中文](./biological-sciences/31254.49.DELTASCIENCE.V1.Q04/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.Q06`](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06) | 42 批次 TMT 桥接归一化到底保留了什么？ | `3101`、`4905` | 7,200 秒 / 1,800 秒 | [英文](./biological-sciences/31254.49.DELTASCIENCE.V1.Q06/README.md) · [中文](./biological-sciences/31254.49.DELTASCIENCE.V1.Q06/README_zh.md) |

### 生物医学与临床科学（`biomedical-and-clinical-sciences/`，1 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.O03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.O03) | 结节性痒疹成纤维细胞病理状态的跨队列发现与多组学验证 | `3204`、`3102` | 28,800 秒 / 7,200 秒 | [英文](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/README.md) · [中文](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/README_zh.md) |

### 化学科学（`chemical-sciences/`，4 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.C.01`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.01) | PARP1 先导优化：亲和力、类药性、溶解度与骨架多样性的协同优化 | `3404`、`3214` | 18,000 秒 / 86,400 秒 | [英文](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/README.md) · [中文](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.01/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.C.03`](https://cstr.cn/31254.49.DELTASCIENCE.V1.C.03) | BCL2 / BCL-XL 选择性分子设计 | `3404`、`3214` | 18,000 秒 / 86,400 秒 | [英文](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/README.md) · [中文](./chemical-sciences/31254.49.DELTASCIENCE.V1.C.03/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.LKM.0006`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LKM.0006) | 甲胺–酸簇的 ¹⁵N NMR 化学位移与络合平衡建模 | `3406`、`3407` | 28,800 秒 / 600 秒 | [英文](./chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/README.md) · [中文](./chemical-sciences/31254.49.DELTASCIENCE.V1.LKM.0006/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.R.DAN.12`](https://cstr.cn/31254.49.DELTASCIENCE.V1.R.DAN.12) | Danicopan 系列 `DAN-US2019-EX395`：开放路线逆合成与多路线排序 | `3405` | 28,800 秒 / 28,800 秒 | [英文](./chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/README.md) · [中文](./chemical-sciences/31254.49.DELTASCIENCE.V1.R.DAN.12/README_zh.md) |

### 工程学（`engineering/`，3 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.CWQ.3`](https://cstr.cn/31254.49.DELTASCIENCE.V1.CWQ.3) | 自由表面非晶固体的剪切模量与非仿射弹性响应 | `4016`、`5104` | 57,600 秒 / 600 秒 | [英文](./engineering/31254.49.DELTASCIENCE.V1.CWQ.3/README.md) · [中文](./engineering/31254.49.DELTASCIENCE.V1.CWQ.3/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.017`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.017) | LiSi 晶体结构、形成能与电荷转移 | `4016`、`3403` | 28,800 秒 / 600 秒 | [英文](./engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/README.md) · [中文](./engineering/31254.49.DELTASCIENCE.V1.SCIENCE.017/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.T14`](https://cstr.cn/31254.49.DELTASCIENCE.V1.T14) | 陷阱取向与工艺控制联合优化的稳健选择性释放 | `4016`、`5104` | 3,600 秒 / 120 秒 | [英文](./engineering/31254.49.DELTASCIENCE.V1.T14/README.md) · [中文](./engineering/31254.49.DELTASCIENCE.V1.T14/README_zh.md) |

### 数学科学（`mathematical-sciences/`，1 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.023`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023) | 100 维偏微分方程的 Deep BSDE 求解与敏感性研究 | `4901`、`4903`、`4611` | 24,000 秒 / 1,800 秒 | [英文](./mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/README.md) · [中文](./mathematical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.023/README_zh.md) |

### 物理科学（`physical-sciences/`，4 题）

| 中国科技资源标识（CSTR） | 题目主题 | ANZSRC 2020 代码 | 解题 / 评分时限 | 说明文档 |
| :--- | :--- | :--- | :---: | :---: |
| [`31254.49.DELTASCIENCE.V1.FUS.0001`](https://cstr.cn/31254.49.DELTASCIENCE.V1.FUS.0001) | 托卡马克自由边界平衡求解优化（MAST-U 放电 45425） | `5106`、`4903` | 14,400 秒 / 43,200 秒 | [英文](./physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/README.md) · [中文](./physical-sciences/31254.49.DELTASCIENCE.V1.FUS.0001/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.LH.1`](https://cstr.cn/31254.49.DELTASCIENCE.V1.LH.1) | 仿星器准轴对称边界优化（`PRECISE_QA`） | `5106` | 86,400 秒 / 43,200 秒 | [英文](./physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/README.md) · [中文](./physical-sciences/31254.49.DELTASCIENCE.V1.LH.1/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.QI.0002`](https://cstr.cn/31254.49.DELTASCIENCE.V1.QI.0002) | 噪声适配量子编码与恢复电路的门误差容忍度优化 | `5108`、`4613` | 43,200 秒 / 3,600 秒 | [英文](./physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/README.md) · [中文](./physical-sciences/31254.49.DELTASCIENCE.V1.QI.0002/README_zh.md) |
| [`31254.49.DELTASCIENCE.V1.SCIENCE.053`](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.053) | Ca₃Co₂O₆ 位点磁矩与自旋态判定 | `5104`、`4016` | 28,800 秒 / 600 秒 | [英文](./physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/README.md) · [中文](./physical-sciences/31254.49.DELTASCIENCE.V1.SCIENCE.053/README_zh.md) |

---

## 标准 Harbor 题包结构

每道题均遵循可复现的 Harbor `schema_version = "1.4"` 容器化目录结构：

```text
tasks/
├── README.md
├── README_zh.md
├── SHA256SUMS                    # 覆盖 tasks/ 下全部文件的 SHA-256 校验清单
└── <一级学科>/
    └── <完整 CSTR>/
        ├── ASSET_HASHES.json     # 覆盖本题除清单自身外全部文件的 SHA-256 清单
        ├── README.md             # 英文题目总览、元数据、CSTR 与验收说明
        ├── README_zh.md          # 中文题目总览
        ├── instruction.md        # 完整题面、科学约束与交付物规范
        ├── task.toml             # 算力资源（CPU/内存/GPU）、时限与 ANZSRC 元数据
        ├── scoring.json          # （如适用）连续分评分规则说明
        ├── environment/          # Dockerfile（及多容器 compose）与锁定版本依赖/输入
        ├── tests/                # 独立评分器脚本与定量科学验收规则
        └── solution/             # （如适用）参考验证脚本（评测时与解题容器严格隔离）
```

---

## 构建与校验

进入 `tasks/` 目录即可校验全部文件的 SHA-256 摘要，并在 `linux/amd64`（或兼容模拟环境）上构建任意题目的容器镜像。所有基础镜像与预构建镜像均在公开仓库 `registry.dp.tech/public` 上按 SHA-256 摘要锁定。

```sh
cd tasks
shasum -a 256 -c SHA256SUMS

# 示例：分别构建 Q04 的解题镜像与独立评分镜像
task_dir="biological-sciences/31254.49.DELTASCIENCE.V1.Q04"
name="31254.49.deltascience.v1.q04"
docker build --platform linux/amd64 -t "deltascience/$name:agent" "$task_dir/environment"
docker build --platform linux/amd64 -t "deltascience/$name:verifier" "$task_dir/tests"
```

### 运行说明

- 请使用支持 `schema_version = "1.4"` 的 Harbor 运行器。
- **独立评分模式（12 题）**：分别构建 `environment/` 与 `tests/`；仅将 `task.toml` 中声明的交付产物按原绝对路径传入评分容器，关闭评分端网络并执行 `/tests/test.sh`。评分器、参考解、隐藏参考数据与评分日志须与解题端严格隔离。
- **共用环境模式（`CWQ.3`、`T14`）**：仅需构建 `environment/Dockerfile`；提交后由运行器将 `tests/` 挂载至 `/tests` 并执行 `/tests/test.sh`。
- **多容器服务模式（`R.DAN.12`）**：通过 `environment/docker-compose.yaml` 编排，并搭配独立隔离评分容器（`pkscience-r-dan-12-isolated-grader`）。
- **大体积公开数据集说明（`O03`）**：95 份标准输入文件合计约 1.46 GB（部分单文件超过 GitHub 100 MB 仓库上限），已打包发布至 [`v1.1` GitHub Release](https://github.com/deepmodeling/DeltaScience/releases/tag/v1.1)（`31254.49.DELTASCIENCE.V1.O03-inputs.tar`）；下载、SHA-256 校验与解压命令详见 [`biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/environment/inputs/README.md`](./biomedical-and-clinical-sciences/31254.49.DELTASCIENCE.V1.O03/environment/inputs/README.md)。
- 请保留科学数据与第三方资产的原始许可声明和学术引用。

---

## 合规与防污染声明

> **重要提示**：任何机构或个人**不得将 DeltaScience 评测集题目（含本仓库开源代表题目、题面、参考方案与评分脚本）及其改写、翻译、变体用于训练、微调、蒸馏任何模型，或用于生成合成训练数据**；不得批量爬取、商业销售或用于营利活动。
