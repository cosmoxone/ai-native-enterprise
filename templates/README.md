# 模板库 · Templates

> 配套《构建 AI 原生企业》七大模块使用。复制后填写，不要直接在模板原件上写实际内容；建议实例放到 `cases/`、`data/` 或对应业务目录。

| 模板 | 适用模块 | 用途 |
|---|---|---|
| [01-use-case-card.md](./01-use-case-card.md) | 01 全量落地 | 单个 AI 场景的完整定义、评估与立项 |
| [01-use-case-inventory.csv](./01-use-case-inventory.csv) | 01 全量落地 | 场景盘点总表字段（可直接用 Excel/飞书多维表打开） |
| [02-agent-production-checklist.md](./02-agent-production-checklist.md) | 02 多 Agent | Agent/多 Agent 系统上线前检查清单 + 交接消息骨架 |
| [03-case-study-template.md](./03-case-study-template.md) | 03 案例沉淀 | 内外部最佳实践案例的统一写法 |
| [04-tool-poc-scorecard.md](./04-tool-poc-scorecard.md) | 04 工具雷达 | 企业级 AI 工具 POC 评分与采购评审 |
| [04-tool-radar.csv](./04-tool-radar.csv) | 04 工具雷达 | 工具雷达清单字段 |
| [05-token-unit-economics.md](./05-token-unit-economics.md) | 05 Token 经济 | 单次任务成本、ROI、API vs 私有化测算模型 |
| [06-benchmark-company-template.md](./06-benchmark-company-template.md) | 06 全球标杆 | 标杆公司七维研究模板 |
| [07-marketing-battle-plan.md](./07-marketing-battle-plan.md) | 07 营销专线 | 8–12 周营销攻坚战役模板 |
| [07-rd-delivery-baseline.md](./07-rd-delivery-baseline.md) | 07 研发专线 | 研发效能基线、五闸门与质量机制 |
| [fact-and-decision-templates.md](./fact-and-decision-templates.md) | 01/03/05 | 事实卡与决策记录（含「反悔信号」） |
| [human-agent-task-card.md](./human-agent-task-card.md) | 02/07 | 人机协同任务卡、自动化四分法与保留区 |

## 使用约定

1. **事实与观点分开**：所有数字必须能挂到来源（链接、报表、访谈），无来源先写「待核验」。
2. **先有基线再谈收益**：没有历史基线或对照组的 ROI 预测，标记为假设。
3. **版本化**：模板本身变更请走 PR，并在文件头更新版本号；实例文件注明所用模板版本。
4. **CSV 编码**：统一 UTF-8；含逗号的字段用双引号包裹。
