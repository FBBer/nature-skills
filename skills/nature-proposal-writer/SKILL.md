---
name: researchwrite
description: "Compose, revise, or audit research proposals, opening reports, and research plans from supporting evidence. Use for 研究计划、开题报告、科研项目申请书. Invoked as researchwrite for compatibility; use nature-writing for general manuscript sections."
license: MIT
metadata:
  hermes:
    tags: [research, writing, proposal, revision, qa, multi-agent]
    related_skills: [brainstorming, professor, avoid-ai-writing, docx]
---

# researchwrite 科研计划与开题报告

围绕评审要判断的问题组织材料。说明为什么值得研究，怎样得到可检验的答案，现有条件能支持到哪一步。把已有事实、初步结果、未来计划与尚待验证的假设分开。保留用户的学科术语和模板要求，不把预期结果写成已完成成果。

按任务选用[从构思起草](references/compose-mode.md)、[修订现稿](references/revise-mode.md)或[补写与重构](references/hybrid-mode.md)。只改一个研究问题或局部段落时直接交付改稿，核对与相邻目标和证据的关系。分阶段任务沿用[已确定的边界](references/partial-proposal-scope.md)，不重开已确认的研究方向。

完整项目按[项目结构](references/project-structure.md)和[基础材料](references/foundation-files.md)建立或复用 research_canon、evidence_table、argument_map 和分节约定。先检查研究问题、比较对象、评价方法、资源与替代方案，再选择章节顺序。根据[资源索引](manifest.yaml)读取所需模板、中文写作或[导出说明](references/export-archive.md)。遵守申报书字段和字数上限。修改引文后核对编号及来源。

用户要求审查时先查科学逻辑与可行性，再查表达、引文和格式。按问题选择专业视角，不把自检写成独立专家意见。需要评分才用[评价量表](references/evaluation-rubric.md)，逐项给出依据。按[检查表](references/validation-checklist.md)核验交付材料。遇到证据不足时缩小承诺，标明影响决策的缺口。遵循[停止条件](references/stopping-rules.md)，不为提高形式分反复重写。
