# 市调大赛 Skills

为参加全国大学生市场调查与分析大赛的团队和指导教师提供四个可独立使用的中文技能。支持 Codex 与 WorkBuddy。一般市场调查也可以用它们诊断抽样、解释已有结果或修改报告。

| 任务 | 选择技能 | 可以直接这样问 |
| --- | --- | --- |
| 选题与开题 | [shidiao-topic-selection](skills/shidiao-topic-selection/SKILL.md) | 我们只能在三家食堂招募。这个渠道能解释全市老人为什么不去食堂吗？ |
| 分析方法与验证 | [shidiao-analysis-methods](skills/shidiao-analysis-methods/SKILL.md) | 为什么跳过意愿题的人不能一律当作“不愿意”？请讲解如何核对分母。 |
| 报告与答辩 | [shidiao-report-writing](skills/shidiao-report-writing/SKILL.md) | 请对照表 2 审阅已有摘要，指出哪些判断超出了证据，再模拟一轮评委追问。 |
| 提交审查 | [shidiao-quality-review](skills/shidiao-quality-review/SKILL.md) | 报告和答辩页分别用了 120/200 与 120/240。请列出核对顺序和修复后的验收标准。 |

## 使用前先分清场景

**第十七届参赛团队**请先说明组别、赛段和任务，附上团队自己完成的草稿与适用通知。各组通知附件 5 对 AI 使用有明确限制。技能提供诊断、方法讲解、局部表达反馈和模拟提问。调查方案、问卷、数据分析和核心发现由团队独立完成。请保留真实交互记录，按要求标注并提交 AI 附录。

**一般调查或教学练习**可以注明非参赛用途。按需要提供脱敏数据字典、汇总表、问卷、清理日志或已有分析。缺少明细时，技能区分可由现有材料验证的判断与待补证据。技能本身不含调查数据、统计服务或外部接口，联网核实和实际计算取决于使用环境。

例如，团队在问卷中只询问了再次购买的意愿。可用选题技能判断目标人群是否合适，用分析技能检查分母，再让报告技能核对“意愿”有没有被改成“复购率”，最后用审查技能比对摘要和答辩稿。沿用研究问题编号 RQ1 和发现编号 F01 即可交接，无需固定顺序或全部安装。

## WorkBuddy

已取得单项 ZIP 时，在桌面端进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」，选择需要的 ZIP，并在「已安装」中核对名称与启用状态。[桌面端使用说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

如需从源码生成 ZIP，在仓库根目录运行以下命令。仅构建时需要 Python 3 和 PyYAML。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML
.venv/bin/python tools/build_workbuddy.py
```

`dist/` 中生成四个独立 ZIP。每包包含同名目录中的 `SKILL.md` 和入口实际引用的参考资料。GitHub 的整仓下载包用于获取源码，无法替代单项 ZIP。

发布者可在 [workbuddy.json](workbuddy.json) 维护版本、署名、中英文展示信息与示例。构建器保留原始 Codex 入口，按 [WorkBuddy 开放平台规范](https://open.workbuddy.cn/docs/skill) 生成市场入口及 `@references/` 引用，并核对目录名、示例、引用、四份规则的一致性与解压内容。公开发布仍需在开放平台单独提交审核。

## Codex

在能访问本仓库的 Codex 对话中发送以下请求。

```text
请使用 skill-installer，从 xiaoningwang/shidiao-skills 安装以下四个技能：
skills/shidiao-topic-selection
skills/shidiao-report-writing
skills/shidiao-analysis-methods
skills/shidiao-quality-review
```

安装后在下一轮对话中使用。

### 手动安装到 Codex

先克隆仓库，再将需要的技能文件夹复制到 Codex 用户技能目录。以下命令适用于 macOS/Linux，遇到同名技能会跳过，保留已有修改。

```bash
gh repo clone xiaoningwang/shidiao-skills
cd shidiao-skills
skill_dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_dest"
for skill in skills/shidiao-*; do
  name="$(basename "$skill")"
  if [ -e "$skill_dest/$name" ]; then
    echo "已存在，跳过：$name"
  else
    cp -R "$skill" "$skill_dest/$name"
  fi
done
```

更新已有安装时，先备份个人修改，再比较仓库新版与本地版本。

安装后可在请求前加上 `请使用 $shidiao-quality-review` 等技能名，或直接使用上表中的自然语言问题。

## 竞赛依据与维护

[规则快照和原文链接](skills/shidiao-quality-review/references/sources-and-rules.md)核对至 2026-12-31，范围包括第十七届四组实践赛通知与关键附件、两轮企业增题通知。正式提交前仍须核对修订、所在赛区和学校的具体要求。本项目不代表赛事主办方。

四个目录各自保留同一份规则文件，单独安装即可查阅。更新时同步四份，并记录适用的届次、组别、阶段、发布日期、原文位置与核验日。改动后可用表中问题试用，并检查以下情况。

- 招募只覆盖到店者时，应指出对未到店者的覆盖缺口。
- 缺少真实行为记录时，不能从意愿推算实际复购率。
- 参赛项目遇到要求直接代做问卷或分析时，应给团队可自行完成的检查步骤。
- 报告与演示稿的分母冲突时，应追查题目、跳转和样本版本，不能任选一个数字。

方法依据为《市场调查与数据分析实战》书稿。仓库不包含书稿原件，尚未指定开源许可证。书稿及第三方资料的权利归相应权利人所有。
