# 市调大赛助手 · Shidiao Assistant

面向全国大学生市场调查与分析大赛的中文技能。参赛团队和指导老师只需安装一个 `shidiao-assistant`，就能用同一份材料检查选题与抽样、判断方法是否适用、审阅报告、练习答辩和核对提交要求。

**[在 WorkBuddy 免费打开市调大赛助手](https://www.workbuddy.cn/share/asset?shareCode=ebi3n36T1waNgYGlR9XL5K&sig=iqq14DeoOiyaIXdn)** · [查看产出示例](#产出示例) · [查看六条原则](#方法与质量原则)

## 快速安装

**WorkBuddy**　打开上方链接，点击「在 WorkBuddy 打开」。也可以在技能市场搜索「市调大赛助手」，认准开发者「抽样调查之家」。

**Codex / Claude Code**　在已安装 Node.js 和 Git 的电脑上，进入要使用技能的项目目录，运行这一行。

```bash
npx skills add xiaoningwang/shidiao-skills
```

仓库只有一个技能。要指定工具，可在命令末尾加 `-a codex` 或 `-a claude-code`。安装后开一个新对话，试试下面的问题。[Skills CLI 使用说明](https://skills.sh/docs/cli)

<details>
<summary>不用 npx？在 Codex 对话中安装，或用 Git 手动安装</summary>

在 Codex 中直接发送这句话。

> 请用 skill-installer 从 xiaoningwang/shidiao-skills 安装 skills/shidiao-assistant。

也可以用 Git 下载仓库，无需 GitHub CLI。

```bash
git clone https://github.com/xiaoningwang/shidiao-skills.git
```

把下载目录中的 [skills/shidiao-assistant](skills/shidiao-assistant) 整个文件夹复制到目标项目的 `.agents/skills/`（Codex）或 `.claude/skills/`（Claude Code）下，保留 `references/`。以 Codex 为例，入口应为 `.agents/skills/shidiao-assistant/SKILL.md`。

如果装过[旧版四项技能](https://github.com/xiaoningwang/shidiao-skills/tree/92a9be19a46ff07d0c7b1c33c3034548bddd7a0f)，先备份个人修改，再按需停用旧项，避免重复触发。

</details>

## 产出示例

**社区养老服务 · 虚构教学案例，非参赛作品。** 以下只展示分析思路，没有实际调查数据或调查结果。

> 我们在三个社区各选了一个助餐点，只访问当天来吃饭的老人。想知道全市老年人为什么不用助餐服务，这些访谈能回答吗？请列一张问题—变量—方法矩阵。

**不能。** 从未用过助餐服务的老人不会出现在这批就餐者中。即使在三个社区访到了未使用者，也还需说明样本能否代表全市。先对照访谈记录，看看有没有下表需要的变量。

| 研究问题 | 需要的变量 | 方法与结论范围 |
| --- | --- | --- |
| 受访者有多常来吃饭？ | 过去 30 天在该点用餐次数 | 按人去重，列出次数分布和中位数。常客更容易被访到，结果只描述受访者。 |
| 三个点的等候体验有何不同？ | 助餐点、对当天等候时间的满意度（五档） | 分点列出各档人数与比例，分母为该点有效回答此题的人数。 |
| 从未使用服务的老人有哪些顾虑？ | 是否使用过、未使用原因（多选） | 现有样本缺少这群人，无法估计。需另行接触未使用者，不能用就餐者的猜测替代。 |

**可以接着问**　“我们把结论改成了‘受访就餐者的体验’。请看摘要和答辩稿，找出仍然写成‘全市老人’的地方，标注页码和原句。”

## 从选题到提交

| 环节 | 直接这样问 |
| --- | --- |
| [选题与开题](skills/shidiao-assistant/references/topic.md) | 这是团队拟定的两个选题。按能接触到的人群和可取得的证据看，哪个更可行？ |
| [分析方法与验证](skills/shidiao-assistant/references/analysis.md) | 跳过意愿题和看到题目但未作答的人，分别应如何处理？ |
| [报告与答辩](skills/shidiao-assistant/references/report.md) | 对照表 2 找出摘要里的过度推断，再扮演评委逐题追问。 |
| [质量与提交审查](skills/shidiao-assistant/references/review.md) | 报告和答辩页分别用了 120/200 与 120/240。按什么顺序查，怎样才算改对？ |

在同一对话中，助手沿用材料版本和编号，核对研究问题、证据与结论。换到新对话时，可附上前一次的核对表和更新过的材料。只提供有权使用的脱敏资料。联网核实和实际计算取决于使用环境。

## 方法与质量原则

1. 选题必须对应明确的决策主体、研究对象和可获得的证据。
2. **方法服从研究问题、变量类型和抽样设计，不以模型数量证明水平。**
3. 保留原始数据、清理日志和版本记录，避免只凭单一异常阈值删样本。
4. 横截面关联、模型拟合和特征重要度不能单独证明因果。
5. 结论回溯到结果，建议对应行动主体、实施条件和评价指标。
6. AI 辅助须人工核验，不能伪造问卷、访谈、引用或过程证明。

一般调查和教学练习中，**没有真实数据时只生成方案或明确标识的模板，不编造调查结果。** 参赛作品还须遵守下列限制。

### 参赛时如何使用

第十七届参赛团队请说明组别和赛段，附上团队自己的草稿与适用通知。按各组通知附件 5，助手可用于问题诊断、方法讲解、局部表达反馈和模拟追问。调查方案、问卷、数据分析和核心发现由团队独立完成。请保留真实交互记录，按要求标注并提交 AI 附录。

[规则快照和原文链接](skills/shidiao-assistant/references/sources-and-rules.md)核对至 2026-12-31，覆盖第十七届四组实践赛通知、关键附件和两轮企业增题通知。提交前请核对最新修订、赛区和学校通知。本项目不代表赛事主办方。

<details>
<summary>维护者说明 · 从源码构建 WorkBuddy 安装包</summary>

在仓库根目录运行以下命令。只有构建步骤需要 Python 和 PyYAML。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML
.venv/bin/python tools/build_workbuddy.py
```

产物为 `dist/shidiao-assistant.zip`，内含一个技能目录、一份 SKILL.md 和五份参考资料。在 WorkBuddy 桌面端进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」选择 ZIP。[官方使用说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

打包工具读取[双语展示信息](workbuddy.json)，按[开放平台技能规范](https://open.workbuddy.cn/docs/skill)转换参考资料链接并检查解压内容。发布时将[图标源文件](market/icon.svg)导出为 512×512 PNG 单独上传。

四个环节共用一份规则文件。更新时记录届次、组别、阶段、发布日期、原文位置与核验日。用上面的案例和提问检查样本覆盖、意愿与行为、分母冲突和参赛辅助边界。

</details>

方法依据为《市场调查与数据分析实战》书稿。仓库不包含书稿原件，尚未指定开源许可证。书稿及第三方资料的权利归相应权利人所有。
