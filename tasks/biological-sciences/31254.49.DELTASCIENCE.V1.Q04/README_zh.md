# Tet1亚型甲基化互反效应的重复一致性

[English](README.md) · 简体中文

[CSTR 31254.49.DELTASCIENCE.V1.Q04](https://cstr.cn/31254.49.DELTASCIENCE.V1.Q04)

比较不同生物学重复中的甲基化百分比，判断哪些互反效应具有重复一致性。

[题面](instruction.md)说明科学要求和提交格式。[Harbor 配置](task.toml)规定运行时限。

解题 7,200 秒 · 评分 1,800 秒

向独立评分容器传递的文件或目录

- `/workspace/output`

reward 为 0 或 1，表示是否达到完成条件。原始分数在 reward.json 的 native_score 字段中。

[输入清单](environment/public/input_index.json)记录了分发数据的校验值。

[解题环境](environment/Dockerfile)和[评分环境](tests/Dockerfile)分别构建。命令见[使用说明](../../README_zh.md)。
