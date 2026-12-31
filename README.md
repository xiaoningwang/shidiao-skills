# 市调大赛助手 · Shidiao Assistant

一个中文技能，覆盖选题与开题、分析方法、报告与答辩、质量审查。既能只改一句话，也能用同一组证据检查完整项目。支持 Codex 和 WorkBuddy。

## 一次安装，按需使用

| 任务 | 直接这样问 |
| --- | --- |
| [选题与开题](skills/shidiao-assistant/references/topic.md) | 只能在三家社区食堂招募，能解释全市老人为什么不去食堂吗？ |
| [分析方法与验证](skills/shidiao-assistant/references/analysis.md) | 跳过意愿题和看到题目但未作答的人，分别应如何处理？ |
| [报告与答辩](skills/shidiao-assistant/references/report.md) | 对照表 2 找出摘要里的过度推断，再扮演评委逐题追问。 |
| [质量与提交审查](skills/shidiao-assistant/references/review.md) | 报告和答辩页分别用了 120/200 与 120/240。按什么顺序查，怎样才算改对？ |

也可以一次跨越多个环节。例如“题目写实际复购，问卷只问复购意愿，摘要又说促销提升了销量。请从研究问题、测量和结论一路查到答辩页，给出一份修改清单。”

在同一对话中，助手沿用已有项目背景、材料版本和编号，把研究问题、证据、发现与修复动作对应起来。换到新对话时，可附上前一次的核对表和更新过的材料。

## 使用前先分清场景

**第十七届参赛团队**请先说明组别、赛段和任务，附上团队自己完成的草稿与适用通知。各组通知附件 5 对 AI 使用有明确限制。技能提供诊断、方法讲解、局部表达反馈和模拟提问。调查方案、问卷、数据分析和核心发现由团队独立完成。请保留真实交互记录，按要求标注并提交 AI 附录。

**一般调查或教学练习**可以注明非参赛用途。按需要提供脱敏数据字典、汇总表、问卷、清理日志或已有分析。缺少明细时，技能区分可由现有材料验证的判断与待补证据。技能本身不含调查数据、统计服务或外部接口，联网核实和实际计算取决于使用环境。

## WorkBuddy

从源码构建时在仓库根目录运行以下命令。只有构建步骤需要 Python 和 PyYAML。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML
.venv/bin/python tools/build_workbuddy.py
```

只生成一个 `dist/shidiao-assistant.zip`。在 WorkBuddy 桌面端进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」，直接选择这一份 ZIP，安装后在「已安装」中搜索“市调大赛助手”。[官方使用说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

[双语展示信息](workbuddy.json)与[图标源文件](market/icon.svg)供维护者使用。打包工具按[开放平台技能规范](https://open.workbuddy.cn/docs/skill)生成市场入口，转换参考资料链接并检查解压内容。ZIP 只有一个技能目录、一份 SKILL.md 和五份参考资料。公开发布时头像需单独导出为 512×512 PNG 上传。

## Codex

在能访问该仓库的 Codex 对话中发送以下请求。

```text
请用 skill-installer 从 xiaoningwang/shidiao-skills 安装 skills/shidiao-assistant。
```

安装后可在下一轮使用 `$shidiao-assistant`，也可直接描述任务。手动安装时，把整个 [shidiao-assistant](skills/shidiao-assistant) 目录复制到 Codex 用户技能目录。若已单独安装旧版四项技能，请先确认个人修改已备份，再按需停用旧项以避免重复触发。旧版保存在[整合前的提交](https://github.com/xiaoningwang/shidiao-skills/tree/92a9be19a46ff07d0c7b1c33c3034548bddd7a0f)。

## 竞赛依据与维护

[规则快照和原文链接](skills/shidiao-assistant/references/sources-and-rules.md)核对至 2026-12-31，范围包括第十七届四组实践赛通知与关键附件、两轮企业增题通知。正式提交前仍须核对修订、所在赛区和学校的具体要求。本项目不代表赛事主办方。

四个环节共用一份规则文件。更新时记录适用的届次、组别、阶段、发布日期、原文位置与核验日。改动后可用表中问题试用，并检查以下情况。

- 招募只覆盖到店者时，应指出对未到店者的覆盖缺口。
- 缺少真实行为记录时，不能从意愿推算实际复购率。
- 参赛项目遇到要求直接代做问卷或分析时，应给团队可自行完成的检查步骤。
- 报告与演示稿的分母冲突时，应追查题目、跳转和样本版本，不能任选一个数字。

方法依据为《市场调查与数据分析实战》书稿。仓库不包含书稿原件，尚未指定开源许可证。书稿及第三方资料的权利归相应权利人所有。
