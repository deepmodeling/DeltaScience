# 100维偏微分方程的Deep BSDE求解与敏感性研究

[English](README.md) · 简体中文

[CSTR 31254.49.DELTASCIENCE.V1.SCIENCE.023](https://cstr.cn/31254.49.DELTASCIENCE.V1.SCIENCE.023)

复现高维偏微分方程的数值解，分析参数敏感性并提交训练证据。

[题面](instruction.md)说明科学要求和提交格式。[Harbor 配置](task.toml)规定运行时限。

解题 24,000 秒 · 评分 1,800 秒

向独立评分容器传递的文件或目录

- `/app/outputs`

[连续分规则](scoring.json)列出了原始分数及换算方式。历史通过判定单独记录。

[解题环境](environment/Dockerfile)和[评分环境](tests/Dockerfile)分别构建。命令见[使用说明](../../README_zh.md)。
