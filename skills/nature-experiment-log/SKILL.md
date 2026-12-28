---
name: nature-experiment-log
description: "整理实验记录、照片、语音转录和读数，生成或补充带 YAML 的 Markdown 实验日志。支持本地文件、飞书和 Obsidian。Use for experiment logs and traceable lab notes."
license: MIT
metadata:
  author: Jiahao8595
  hermes:
    tags: [research, experiment, logging, feishu, obsidian, automation]
    related_skills: [nature-literature-pipeline, feishu-cli-integration, obsidian]
---

# 实验日志

根据本次材料和用户已有记录习惯，组织成可追溯的 Markdown 日志。补记一个读数时只改对应记录，保留样品、批次和原始单位。指定了实验室模板就沿用，未指定时用 YAML 记录实验编号、日期、样品、条件和来源，正文说明操作、观察、异常和待核实项。

优先用当前能读取的原始材料。照片、语音转录、手写值和计算结果要能追溯到文件、时间或位置。区分实测、推算与解释，保留冲突读数。看不清的符号、单位或时间标为待核实。无法读取图片或音频时，先整理可读部分，再索取影响判断的局部截图或转录。不要用示例数值填空。

- 沿用已有编号。新建时可用 `体系-设备-YYMMDD-序号` 与 `体系-候选编号-B序号`，先检查重号。跨实验沿用同一批次。没有日期、来源或编号依据时保留待定字段。
- 未指定保存位置时直接返回日志。指定后在目标目录保存，按需使用 `实验日志/体系/类型/实验编号.md`，附件原样复制到 `raw/experiments/` 并核对链接。避免覆盖原件。仅访问获准的飞书群和附件，保留消息标识。
- 根据任务参考[浸泡](references/example-log.md)、[电化学](references/example-electrochemical.md)或[热稳定性](references/example-thermal-stability.md)示例。启用 Obsidian 时再选用[索引、异常及设备模板](manifest.yaml)。只报告实际写入的位置。
