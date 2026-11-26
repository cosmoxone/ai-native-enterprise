# 构建 AI 原生企业 · Building the AI-Native Enterprise

[![Version V1.0](https://img.shields.io/badge/version-V1.0-orange)](./v1/README.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](./LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-lightgrey.svg)](./LICENSE-DOCS)
[![GitHub issues](https://img.shields.io/github/issues/cosmoxone/ai-native-enterprise)](https://github.com/cosmoxone/ai-native-enterprise/issues)

> 一个公开共建的企业 AI Native 研究与实践手册（Open Playbook）。
> 从「用 AI 提效」走向「以 AI 重构业务、组织与成本结构」。
>
> 仓库地址：<https://github.com/cosmoxone/ai-native-enterprise>
>
> 状态：🚧 提纲共建中（当前 **V1 纯提纲版**），欢迎提 Issue、认领章节、提交 PR。

> 📑 **版本导航**
> - **V1（当前）**：纯研究提纲——统一编号、一句话说清每个题目，见 [`v1/`](./v1/) 与 [V1 总纲](./v1/README.md)。
> - **V0（调研底稿）**：带核心问题、待验证假设、参考来源与模板说明的展开稿，即根目录 `01-*.md`～`07-*.md`。
> - 版本独立保留、互不覆盖；后续结构性改版新建 `v2/`。

---

## 这是什么

本项目源于一次内部优先级投票：在「构建 AI 原生企业」总主题下，团队用 10 个币、恰好投给 3 个方向的方式，选出了 7 个值得长期研究与共建的子课题。

我们的目标不是写一本正确的白皮书，而是建立一个**可演进、可证伪、可复用**的开放知识库：

- 每个模块先给出研究地图（提纲）和关键问题；
- 后续由共建者补充证据、数据、案例、模板与工具；
- 所有事实性结论必须可溯源，观点、假设与事实分开标注；
- 版本独立发布（V1/V2/V3…），保留演进轨迹，方便前后对比。

> 内容约定：`【事实】` 需附来源；`【观点】` 注明作者；`【假设】` 标注待验证。没有来源的数据先放进「待核验线索」，不要直接写成结论。

---

## 七大模块

| # | 模块 | 核心问题 | V1 提纲（当前） | V0 调研底稿 |
|---|------|----------|----------------|-------------|
| 01 | 全量 AI 业务落地 | 如何把全公司的业务场景盘清楚、排优先级、跑通试点到规模化？ | [v1/01](./v1/01-full-ai-business-landing.md) | [底稿](./01-full-ai-business-landing.md) |
| 02 | 多 Agent 协同 | 10+ 个能自主干活的 Agent 如何分工、通信、共享状态、受控运行？ | [v1/02](./v1/02-multi-agent-collaboration.md) | [底稿](./02-multi-agent-collaboration.md) |
| 03 | 最佳实践沉淀共享 | 如何让内外部优秀案例被真实复用，而不是停留在 PPT 和分享会？ | [v1/03](./v1/03-best-practices-knowledge-sharing.md) | [底稿](./03-best-practices-knowledge-sharing.md) |
| 04 | 前沿工具快速落地 | 如何持续发现、评估、引入企业级 AI Native 工具（不含普通编码 Agent）？ | [v1/04](./v1/04-frontier-tools-radar.md) | [底稿](./04-frontier-tools-radar.md) |
| 05 | 第一性原理：Token 经济 | 以 token 为核心计量单位，AI Native 企业的成本、定价与经营逻辑是什么？ | [v1/05](./v1/05-first-principles-token-economy.md) | [底稿](./05-first-principles-token-economy.md) |
| 06 | 全球标杆实践研究 | Google、微软、OpenAI 等公司在架构、组织与技术应用上做对了什么？ | [v1/06](./v1/06-global-benchmarks.md) | [底稿](./06-global-benchmarks.md) |
| 07 | 营销 / 研发专线攻坚 | 营销获客与产品研发两条核心业务线，如何用专项组打出可量化战果？ | [v1/07](./v1/07-marketing-rd-taskforce.md) | [底稿](./07-marketing-rd-taskforce.md) |

模块之间的关系（建议的阅读/共建顺序）：

```text
05 第一性原理（为什么/账怎么算）
        │
01 全量场景盘点 ── 03 案例沉淀（知识资产循环）
        │
   ┌────┴────┐
07 专线攻坚  02 多Agent协同（规模化后的工程形态）
（业务突破口）        │
        └────┬────┘
          04 工具雷达（武器库）
                 │
          06 全球标杆（外部参照系）
```

---

## 如何参与共建

1. **认领任务**：从 [Issues](https://github.com/cosmoxone/ai-native-enterprise/issues) 或[首批 20 个任务清单](./issues/README.md)中认领，在 issue 下评论即可；V0 各篇末尾也保留了可认领任务。
2. **补充内容**：在对应提纲下填写，建议保留多级标题结构；大改先开 Issue 讨论。
3. **引用来源**：数据、财报、调研结论必须给原始链接与访问日期；优先一手来源（财报、官方文档、论文）。
4. **提交 PR**：PR 描述写清「改了什么、证据是什么、争议点在哪」；流程见 [CONTRIBUTING.md](./CONTRIBUTING.md)。
5. **版本发布**：每个阶段性版本打 tag（如 `v0.2-outline-complete`、`v1.0-outline`），不覆盖旧版本。

> 维护者可使用 [`scripts/create_issues.py`](./scripts/create_issues.py) 一键导入首批 issues（先 `--dry-run` 预演）。

### 建议的内容颗粒度

- 一个结论 = 数据/案例 + 来源 + 适用条件；
- 一个案例 = 背景、痛点、方案、架构、投入产出、踩坑、可复用前提；
- 一个工具 = 定位、部署形态、价格、优劣势、POC 结论、替代项；
- 一个假设 = 验证方法、需要的数据、负责人、截止时间。

---

## 模板库

[templates/](./templates/) 已提供可直接复制使用的表格与清单：

- 场景卡 + 场景盘点 CSV
- Agent 生产上线检查清单（含交接消息 JSON 骨架）
- 案例卡、工具 POC 评分表 + 工具雷达 CSV
- Token 成本与单位经济测算模型
- 标杆公司七维研究模板
- 营销战役模板、研发效能基线与五闸门
- 事实卡 / 决策记录（含反悔信号）/ 指标口径表
- 人机协同任务卡与自动化四分法

## 数据与前期研究

- [data/tool-radar-first-batch.csv](./data/tool-radar-first-batch.csv)：企业级 AI 工具雷达首批 33 条；
- [data/model-token-prices.csv](./data/model-token-prices.csv)：主流模型 token 价格历史（含核验状态与来源）；
- [data/README.md](./data/README.md)：字段说明、核验规则与更新机制；
- [references/前期研究精要-AINative方法论.md](./references/前期研究精要-AINative方法论.md)：前期内部研究的脱敏通用版。

## 目录结构

```text
.
├── README.md                 # 项目入口（本文件）
├── CONTRIBUTING.md           # 贡献指南、脱敏红线、协议说明
├── LICENSE / LICENSE-DOCS    # 代码 MIT / 文档 CC BY-SA 4.0
├── 01-*.md … 07-*.md         # V0 调研底稿
├── v1/                       # V1 纯研究提纲（当前版本）
├── templates/                # 12 个模板/表格
├── data/                     # 工具雷达、token 价格等公开数据
├── issues/                   # 首批 issue 清单与导入说明
├── scripts/                  # 一键导入 issues 等辅助脚本
├── references/               # 脱敏研究精要与长文来源
└── cases/                    # 深度案例（待共建：一公司/一事件一文件）
```

## 方法论源流

本项目在团队前期「AI Native 公司」内部研究（事实层/信号层/编排层/计量层、研发与营销两线、人机协同、学习进化机制等）基础上做公开化与通用化整理，脱敏精要见 [references/](./references/)；涉及具体公司经营数据、客户与定价的内容不进入公开仓库，仅保留可迁移的方法、模板与可核验来源。

---

## 克隆与本地运行

文档与数据仓库无需构建即可阅读；如需导入 issues，使用 Python 3 与 [GitHub CLI](https://cli.github.com/)：

```bash
git clone https://github.com/cosmoxone/ai-native-enterprise.git
cd ai-native-enterprise

gh auth login
python3 scripts/create_issues.py --dry-run   # 预演
python3 scripts/create_issues.py            # 正式创建首批 issues
```

---

## 免责声明

本项目为行业研究与实践交流，不构成投资、采购、法律或审计建议。文中提及的公司、产品与商标归各自所有者所有；引用数据以原始来源为准。

## License

- **代码**（脚本与软件代码）：[MIT](./LICENSE)
- **文档、Markdown、CSV 数据与图文内容**：[CC BY-SA 4.0](./LICENSE-DOCS)

提交贡献即表示同意上述授权。**CosmoxOne 名称、Logo 与商标不随开源协议授权**，详见 [CONTRIBUTING.md](./CONTRIBUTING.md#6-协议与商标)。
