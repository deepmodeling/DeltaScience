# 42批次TMT桥接归一化到底保留了什么？

[English](README.md) · 简体中文

[CSTR 31254.49.DELTASCIENCE.V1.Q06](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q06)

重建蛋白质定量矩阵，分析批次内中心化保留和消除的对比信息。

[题面](instruction.md)说明科学要求和提交格式。[Harbor 配置](task.toml)规定运行时限。

解题 7,200 秒 · 评分 1,800 秒

向独立评分容器传递的文件或目录

- `/workspace/output`

reward 为 0 或 1，表示是否达到完成条件。原始分数在 reward.json 的 native_score 字段中。

构建评分镜像时会自动拼接两份参考表分片并核验原表 SHA-256。构建目录需要同时包含这两份分片。

[输入清单](environment/public/input_index.json)记录了分发数据的校验值。

[解题环境](environment/Dockerfile)和[评分环境](tests/Dockerfile)分别构建。命令见[使用说明](../../README_zh.md)。
