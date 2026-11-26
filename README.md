# 构建 AI 原生企业 · Building the AI-Native Enterprise

[![Version V1.0](https://img.shields.io/badge/version-V1.0-orange)](./README.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](./LICENSE)
[![Docs: CC BY-SA 4.0](https://img.shields.io/badge/docs-CC%20BY--SA%204.0-lightgrey.svg)](./LICENSE-DOCS)
[![GitHub issues](https://img.shields.io/github/issues/cosmoxone/ai-native-enterprise)](https://github.com/cosmoxone/ai-native-enterprise/issues)

> 一个公开共建的企业 AI Native 研究与实践手册（Open Playbook）。
> 从「用 AI 提效」走向「以 AI 重构业务、组织与成本结构」。
>
> 仓库地址：<https://github.com/cosmoxone/ai-native-enterprise>
>
> 状态：🚧 提纲共建中（当前 **V1 纯提纲版**，即根目录 `01-*.md`～`07-*.md`），欢迎提 Issue、认领章节、提交 PR。

> 📑 **版本导航**
> - **V1（当前）**：纯研究提纲——统一编号、一句话说清每个题目，即根目录 `01-*.md`～`07-*.md`；总纲（来源、边界、用法、写作约定）见本 README。
> - **V0（调研底稿）**：带核心问题、待验证假设、参考来源与模板说明的展开稿，整体归档在 [`v0/`](./v0/README.md)，入口见 [V0 README](./v0/README.md)。
> - 版本独立保留、互不覆盖；后续结构性改版新建 `v2/`。

---

## 一、这是什么：投票选出的 7 个主题

本项目源于一次内部优先级投票：在「构建 AI 原生企业」总主题下，团队用 10 个币、恰好投给 3 个方向的方式，选出了 7 个值得长期研究与共建的子课题。

原始投票数据（任务编号 / 名称 / 核心要求三列）：<http://vote.biohuge.cn:3000/投票项目.md>

| # | 主题 | 投票页「核心要求」原文 | V1 分篇 |
|---|---|---|---|
| 1 | 全量 AI 业务落地 | 梳理自身业务场景，完成全量业务场景的 AI 落地分析 | [01](./01-full-ai-business-landing.md) |
| 2 | 多 Agent 协同 | 探索 10 个以上自主干活的 Agent 的协同运行机制 | [02](./02-multi-agent-collaboration.md) |
| 3 | 最佳实践沉淀共享 | 沉淀内外部 AI Native 落地效果突出的优秀案例 | [03](./03-best-practices-knowledge-sharing.md) |
| 4 | 前沿工具快速落地 | 调研企业级 AI Native 前沿工具，排除普通编码类 Agent 工具 | [04](./04-frontier-tools-radar.md) |
| 5 | 第一性原理推演 | 研究以 Token 经济为核心的 AI Native 企业底层运行逻辑 | [05](./05-first-principles-token-economy.md) |
| 6 | 全球标杆实践研究 | 对标全球顶尖企业（如 Google、微软、OpenAI）的架构设计、组织模式或技术应用，形成调研报告供内部参考 | [06](./06-global-benchmarks.md) |
| 7 | 营销/研发专线攻坚 | 针对营销获客和产品研发两个核心业务线成立专项小组，集中资源解决该业务线特有的技术痛点或业务瓶颈 | [07](./07-marketing-rd-taskforce.md) |

我们的目标不是写一本正确的白皮书，而是建立一个**可演进、可证伪、可复用**的开放知识库：

- 每个模块先给出研究地图（提纲）和关键问题；
- 后续由共建者补充证据、数据、案例、模板与工具；
- 所有事实性结论必须可溯源，观点、假设与事实分开标注；
- 版本独立发布（V0/V1/V2…），保留演进轨迹，方便前后对比。

> 内容约定：`【事实】` 需附来源；`【观点】` 注明作者；`【假设】` 标注待验证。没有来源的数据先放进「待核验线索」，不要直接写成结论。

---

## 二、七大模块

| # | 模块 | 核心问题 | V1 提纲（当前） | V0 调研底稿 |
|---|------|----------|----------------|-------------|
| 01 | 全量 AI 业务落地 | 如何把全公司的业务场景盘清楚、排优先级、跑通试点到规模化？ | [01](./01-full-ai-business-landing.md) | [底稿](./v0/01-full-ai-business-landing.md) |
| 02 | 多 Agent 协同 | 10+ 个能自主干活的 Agent 如何分工、通信、共享状态、受控运行？ | [02](./02-multi-agent-collaboration.md) | [底稿](./v0/02-multi-agent-collaboration.md) |
| 03 | 最佳实践沉淀共享 | 如何让内外部优秀案例被真实复用，而不是停留在 PPT 和分享会？ | [03](./03-best-practices-knowledge-sharing.md) | [底稿](./v0/03-best-practices-knowledge-sharing.md) |
| 04 | 前沿工具快速落地 | 如何持续发现、评估、引入企业级 AI Native 工具（不含普通编码 Agent）？ | [04](./04-frontier-tools-radar.md) | [底稿](./v0/04-frontier-tools-radar.md) |
| 05 | 第一性原理：Token 经济 | 以 token 为核心计量单位，AI Native 企业的成本、定价与经营逻辑是什么？ | [05](./05-first-principles-token-economy.md) | [底稿](./v0/05-first-principles-token-economy.md) |
| 06 | 全球标杆实践研究 | Google、微软、OpenAI 等公司在架构、组织与技术应用上做对了什么？ | [06](./06-global-benchmarks.md) | [底稿](./v0/06-global-benchmarks.md) |
| 07 | 营销 / 研发专线攻坚 | 营销获客与产品研发两条核心业务线，如何用专项组打出可量化战果？ | [07](./07-marketing-rd-taskforce.md) | [底稿](./v0/07-marketing-rd-taskforce.md) |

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

## 三、七篇边界与交叉关系（避免重复研究）

七项来自投票，天然有重叠，按「总—分」「机制—工具—证据—经济」分工：

- **01 是「面」**：全量场景的发现、评估、优先级与规模化方法论；**07 是两条「线」的纵深作战**（营销、研发）。01 管通用流程，07 管特定业务线的特有痛点与 8–12 周战役。
- **02 管「自研/编排机制」**：多 Agent 的架构、协议、状态、可靠性与治理；**04 管「外部工具与采购」**：工具地图、POC、安全评审、网关与 FinOps。框架细节归 02，产品选型归 04。
- **03 管「知识资产化与持续情报」**：案例怎么采集、核验、分层、复用与运营；**06 管「公司级深度对标」**：以统一七维框架做可核验的外部标杆研究。03 收「可复用资产结构与信息流」，06 出「一公司一深度报告」。
- **05 是「度量与经济底座」**：Token 成本、单位经济、定价、自建/采购决策；01 的 ROI、04 的 TCO、07 的战役核算都引用 05 的口径与模型，不各自发明算法。
- **06 为其他篇提供外部证据**：标杆的组织、架构、度量与回撤案例，反哺 01/02/04/05/07。

重叠裁决：同一事实在最贴近的一篇主写，其他篇只放结论摘要 + 链接（single source of truth）。例如 DORA 证据主写在 `07-B2`，01/06 引用即可。

---

## 四、这份提纲怎么用

1. **每个编号点是一个可认领的研究/写作单元**，例如 `03-4.2` 表示第 03 篇第 4 章第 2 条。认领时在对应 issue 或 PR 标题中写明编号。
2. **末级条目用一句话说清「研究什么 / 回答什么 / 产出什么」**；正式成文时再补充数据、来源、案例与图表。
3. 提纲允许增删：发现遗漏的子问题直接提 PR；认为某条不成立，在 PR 中说明理由，不要静默删除。
4. 每篇末尾的「待研究问题」是优先级最高的开放假设，适合作为第一批 issue。
5. V0 底稿中的参考链接、模板、数据表不重复搬进 V1；成文时回查：
   - V0 调研底稿：[`v0/`](./v0/README.md)（含说明、假设、来源与模板指引）
   - 模板：[`templates/`](./templates/)
   - 数据：[`data/`](./data/)（工具雷达 33 条、Token 价格历史）
   - 脱敏方法精要：[`references/前期研究精要-AINative方法论.md`](./references/前期研究精要-AINative方法论.md)

---

## 五、如何参与共建

1. **认领任务**：从 [Issues](https://github.com/cosmoxone/ai-native-enterprise/issues) 或[首批 20 个任务清单](./issues/README.md)中认领，在 issue 下评论即可；[V0 各篇](./v0/README.md)末尾也保留了可认领任务。
2. **补充内容**：在对应提纲下填写，建议保留多级标题结构；大改先开 Issue 讨论。
3. **引用来源**：数据、财报、调研结论必须给原始链接与访问日期；优先一手来源（财报、官方文档、论文）。
4. **提交 PR**：PR 描述写清「改了什么、证据是什么、争议点在哪」；流程见 [CONTRIBUTING.md](./CONTRIBUTING.md)。
5. **版本发布**：每个阶段性版本打 tag（如 `v1.0-outline`、`v2.0-outline`），不覆盖旧版本。

> 维护者可使用 [`scripts/create_issues.py`](./scripts/create_issues.py) 一键导入首批 issues（先 `--dry-run` 预演）。

### 建议的第一批共建任务（P0/P1）

**P0（先统一语言与口径，否则各写各的）**

1. `01-1` 统一「全量 / 落地 / 成熟度」定义与阶段判定。
2. `05-4` 建立 Token→任务成本→单位经济的通用公式与计量字段。
3. `03-2` 制定案例数据核验清单与注水识别规则。
4. `06-1` 确定标杆样本、信源分级与统一公司模板。
5. `data/` 两张表的季度核验与字段扩充（工具实测评分、价格更新）。

**P1（高价值、可独立认领）**

- 分行业场景地图（`01-8`，一行业一文件）。
- 多 Agent 拓扑与协议对比的可复现实验（`02-10`）。
- 营销/研发两条专线的真实战役复盘（`07-A`、`07-B`）。
- 重点公司深研：Microsoft、Google、OpenAI、Anthropic、Klarna（`06-3`）。
- 企业级工具分类补全与 POC 实测（`04-2`、`04-4`）。

### 建议的内容颗粒度

- 一个结论 = 数据/案例 + 来源 + 适用条件；
- 一个案例 = 背景、痛点、方案、架构、投入产出、踩坑、可复用前提；
- 一个工具 = 定位、部署形态、价格、优劣势、POC 结论、替代项；
- 一个假设 = 验证方法、需要的数据、负责人、截止时间。

---

## 六、统一写作约定

- **事实 / 公司宣称 / 外部估算 / 作者推断分开标注**；每个关键数字给口径、时间、来源链接与访问日期。
- **来源分级**：A 财报/公告/监管文件/官方文档论文；B 高管访谈/电话会/权威媒体；C 第三方调研/厂商案例（标注利益相关）；D 传闻（仅作线索）。
- **价格与工具信息标注核验状态**：官方已核验 / 历史待复核 / 云厂商转售 / 第三方快照；以官网实时信息为准。
- **公开仓库红线**：不出现未公开的公司名、客户、合同价、折扣、内部系统代号、密钥与个人信息；内部经验只写可迁移的通用方法。
- **版本规则**：根目录 `01-*.md`～`07-*.md` 为 V1 提纲（当前版本）；[`v0/`](./v0/README.md) 为 V0 调研底稿（归档保留，只接受事实纠错与来源补充）；后续结构性改版新建 `v2/`，不覆盖旧版本。
- 文档建议协议：代码 MIT、文档 CC BY-SA 4.0（待社区确认）。

---

## 七、模板库、数据与前期研究

[templates/](./templates/) 已提供可直接复制使用的表格与清单：

- 场景卡 + 场景盘点 CSV
- Agent 生产上线检查清单（含交接消息 JSON 骨架）
- 案例卡、工具 POC 评分表 + 工具雷达 CSV
- Token 成本与单位经济测算模型
- 标杆公司七维研究模板
- 营销战役模板、研发效能基线与五闸门
- 事实卡 / 决策记录（含反悔信号）/ 指标口径表
- 人机协同任务卡与自动化四分法

数据与前期研究：

- [data/tool-radar-first-batch.csv](./data/tool-radar-first-batch.csv)：企业级 AI 工具雷达首批 33 条；
- [data/model-token-prices.csv](./data/model-token-prices.csv)：主流模型 token 价格历史（含核验状态与来源）；
- [data/README.md](./data/README.md)：字段说明、核验规则与更新机制；
- [references/前期研究精要-AINative方法论.md](./references/前期研究精要-AINative方法论.md)：前期内部研究的脱敏通用版。

---

## 八、目录结构

```text
.
├── README.md                 # 项目入口 + V1 提纲总纲（本文件）
├── CONTRIBUTING.md           # 贡献指南、脱敏红线、协议说明
├── LICENSE / LICENSE-DOCS    # 代码 MIT / 文档 CC BY-SA 4.0
├── 01-*.md … 07-*.md         # V1 纯研究提纲（当前版本）
├── v0/                       # V0 调研底稿（归档版本）
│   ├── README.md             # V0 入口与使用说明
│   └── 01-*.md … 07-*.md     # 带说明/假设/来源/模板的展开稿
├── templates/                # 12 个模板/表格
├── data/                     # 工具雷达、token 价格等公开数据
├── issues/                   # 首批 issue 清单与导入说明
├── scripts/                  # 一键导入 issues 等辅助脚本
├── references/               # 脱敏研究精要与长文来源
└── cases/                    # 深度案例（待共建：一公司/一事件一文件）
```

---

## 九、方法论源流

本项目在团队前期「AI Native 公司」内部研究（事实层/信号层/编排层/计量层、研发与营销两线、人机协同、学习进化机制等）基础上做公开化与通用化整理，脱敏精要见 [references/](./references/)；涉及具体公司经营数据、客户与定价的内容不进入公开仓库，仅保留可迁移的方法、模板与可核验来源。

---

## 十、克隆与本地运行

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
