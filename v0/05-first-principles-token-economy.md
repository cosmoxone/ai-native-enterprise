# 05 · 第一性原理：以 Token 经济为核心的 AI Native 企业底层逻辑

> 所属项目：**构建 AI 原生企业（Building the AI-Native Enterprise）**
> 模块状态：🟡 提纲共建中（特别需要真实成本数据、财务模型与可复现测算）
> 最近更新：2026-11-26

---

## 本模块要回答的核心问题

1. 如果把企业的智能活动拆到最小计量单位——token，成本、定价、毛利和经营决策会发生什么变化？
2. Token 的真实成本由哪些层构成？训练、推理、上下文、Agent 多步调用如何叠加？
3. 为什么 Agentic 工作流的成本方差极大？返工、验证、长上下文如何成为主要成本？
4. 如何建立「token 消耗 → 作业成本 → 业务结果」的计量、分摊与优化体系？
5. 按席位、按用量、按结果定价如何演变？AI Native 企业的单位经济模型（UE）与传统 SaaS 有何不同？
6. 自研模型、开源私有化、调用 API 的决策边界在哪里？

**边界**：本模块聚焦经济学与财务逻辑；场景 ROI 流程见 [01](./01-full-ai-business-landing.md)，工具采购见 [04](./04-frontier-tools-radar.md)，标杆公司数据见 [06](./06-global-benchmarks.md)。

---

## 建议提纲

### 1. 第一性原理起点

- 1.1 回到企业的基本问题：为谁创造什么价值、成本由什么构成、交易成本如何变化
- 1.2 AI 改变的是哪一类成本：认知劳动、协调成本、试错成本、边际复制成本
- 1.3 「Token 经济」的定义
  - token 是计算单位、计费单位与价值计量线索；不是加密资产意义上的 token
- 1.4 核心命题（待论证/证伪）
  - 智能的边际成本是否持续下降？下降的速度与结构性例外是什么？
  - 当推理成本趋近于零，什么成为新的稀缺：数据、上下文、分发、信任、结果责任？

### 2. Token 成本结构

- 2.1 Token 如何产生：分词、训练、推理；输入/输出/缓存/推理 token 的区别
- 2.2 技术栈分层成本（待建立可引用的拆解模型）
  - 芯片与硬件、数据中心与电力、基础设施与运维、模型训练与摊销、推理优化与服务编排
- 2.3 训练成本 vs 推理成本
  - 前沿模型训练投入量级、失败轮次与试错系数；推理随调用量增长的运营成本
- 2.4 多模态计价：文本、图像、音频、视频、向量嵌入的计量单位差异
- 2.5 影响单价的工程因素
  - GPU 利用率、折旧年限、电价、自建/租赁、MoE、量化、蒸馏、投机解码、批处理、缓存
- 2.6 价格历史与趋势
  - 主要模型 API 每百万 token 价格变化、开源模型冲击、价格战与套餐/credits 模式

### 3. Agentic 工作流的成本规律

- 3.1 单次交互成本公式（线索）
  - 成本/交互 = 该交互触发的整棵调用树的 token 总量 × 混合单价
- 3.2 上下文膨胀：系统提示、历史、检索内容、工具返回、多轮累积
- 3.3 多 Agent 放大：子 Agent 并行探索、重复检索、结果回传
- 3.4 返工与验证成本
  - 公开研究线索：检查、修复、再验证可能占 Agentic 任务成本的主要部分（需核验具体比例与样本）
- 3.5 自主性带来的方差
  - 同一任务因路径、工具调用、重试不同，成本可能出现数量级差异（待核验）
- 3.6 成本驱动因子清单
  - 任务复杂度、工具数量与返回体积、模型选择、上下文管理、并行度、人工审核、失败率
- 3.7 优化手段
  - 大小模型路由（规划用强模型、执行/阅读用便宜模型）、上下文压缩与外置、缓存、Prompt 精简、批处理、蒸馏微调、终止条件与预算护栏

### 4. 从 Token 到单位经济模型（UE）

- 4.1 计量链路
  - token → 单次任务成本 → 每用户/每订单/每工单成本 → 收入与毛利
- 4.2 关键公式（共建时给出可计算模型）
  - 每交互成本、每活跃用户成本、成本/收入比、毛利影响、盈亏平衡调用量
- 4.3 不同业务形态的单位模型
  - AI 功能嵌入 SaaS（席位+超额用量）
  - 按调用/用量计费的 API 产品
  - 按业务结果计费（解决一个工单、成交一单、生成一条合格线索）
  - AI 数字员工（替代 FTE 的成本对比）
- 4.4 收入侧变化
  - 客单价、扩展率（NRR）、交付成本、毛利率、回款与坏账
- 4.5 成本归属与分摊（AI FinOps）
  - 按部门/场景/客户/模型归集；共享平台成本分摊；预算、配额、告警、异常检测
- 4.6 隐藏成本
  - 数据治理、评测与安全、人工审核、集成、返工、供应商涨价/断供、合规

### 5. 定价模式与商业模式演变

- 5.1 主流定价方式对比
  - 按席位、按用量/token、积分/credits、分层订阅、按结果、混合模式
- 5.2 为什么出现「席位 + 用量上限/超额」与消费额度承诺
- 5.3 结果定价（Outcome-based）的前提
  - 结果可定义、可测量、可归因；风险与责任如何分担
- 5.4 AI Native 对传统软件商业模式的冲击
  - 从卖席位到卖劳动力/业务结果；软件价值与交付成本重新匹配
- 5.5 采购侧：企业如何避免「承诺消费」与真实部署脱节

### 6. 自建、开源与调用的决策模型

- 6.1 三种供给方式的 TCO 结构
  - 公有 API、开源模型私有化、自研/微调模型
- 6.2 决策变量
  - 调用规模、数据敏感度、延迟、定制深度、团队能力、模型代际风险、合规
- 6.3 盈亏平衡测算框架
  - 达到什么调用量，私有化的固定投入才低于 API 变动成本
- 6.4 多模型策略与议价
  - 模型路由、可迁移性、避免单一供应商锁定
- 6.5 数据飞轮与复利
  - 专有数据 → 模型/评测/工作流改进 → 更好结果 → 更多使用；哪些环节真正构成护城河

### 7. 企业经营与组织成本重构

- 7.1 岗位与编制变化
  - 从「按人编排工作」到「按任务/Agent 产能编排」；技术/产品人员占比变化的案例线索
- 7.2 流程成本重算
  - 审批、协调、交接、培训、管理跨度的变化；哪些管理成本会上升
- 7.3 产能与交付周期
  - AI 对吞吐、质量、返工、稳定性的综合影响（联动 [07 研发专线](./07-marketing-rd-taskforce.md) 中的 DORA 证据）
- 7.4 新的经营指标
  - token 收入比、Agent 产能、单位结果成本、AI 毛利率、人机配比
- 7.5 组织变革的财务约束
  - 节省的工时是否转化为利润，取决于业务量、薪酬结构与再配置，而非简单裁员测算

### 8. 财务规划、预算与情景模型

- 8.1 AI 预算编制：实验期、推广期、规模化期的不同结构
- 8.2 敏感性分析
  - token 降价、调用量增长、Agent 步数增加、模型切换、人力变化
- 8.3 投资决策：灯塔项目、平台投入、并购/自研
- 8.4 建立可公开的示例模型（脱敏）
  - 假设页、成本页、收入页、盈亏平衡、敏感性表（建议 CSV/Excel）

### 9. 产业链与宏观视角

- 9.1 算力供需、电力与数据中心约束
- 9.2 模型层利润分配：芯片、云、模型、应用、分发
- 9.3 开源模型与地缘格局对价格的影响
- 9.4 监管、关税、能源政策对成本的潜在影响
- 9.5 与历史技术革命的类比（云、电力、SaaS）及其适用边界

### 10. 待验证假设与研究问题

- [ ] 主流模型每百万 token 价格的年度下降曲线（分输入/输出/推理）
- [ ] 真实企业 Agentic 任务的平均 token 消耗、步数、成本分布
- [ ] 「返工/验证成本占比」在不同行业与任务中的区间
- [ ] 私有化部署相对 API 的盈亏平衡调用量（按模型规模与利用率）
- [ ] 按结果定价在客服、营销、研发等场景的可行性与纠纷模式
- [ ] token 成本下降是否被用量与复杂度上升抵消（杰文斯悖论）
- [ ] AI Native 企业与传统 SaaS 的毛利率、NRR、人均产出对比

---

## 参考资料（初步收集，需核验）

1. The FinOps Foundation：Token Economics — The Atomic Unit of AI Value（AI FinOps、token 计量与价值归因）— https://www.finops.org/insights/token-economics-the-atomic-unit-of-ai-value/
2. Deloitte：The pivot to tokenomics — Navigating AI's new spend dynamics（token 需求非线性、成本溯源）— https://www.deloitte.com/content/dam/assets-zone1/au/en/docs/services/consulting/2026/navigate-economics-ai.pdf
3. McKinsey QuantumBlack：Is that AI agent worth it? Agentic economics and the modern operating model（上下文成本、返工成本、同任务成本方差）— https://www.mckinsey.com/capabilities/quantumblack/our-insights/is-that-ai-agent-worth-it-agentic-economics-and-the-modern-operating-model
4. Cloud Capital：The Economics of AI Infrastructure（成本/交互、成本/用户、毛利公式）— https://www.cloudcapital.co/economics-of-ai-infrastructure
5. arXiv：AI Tokenomics: The Economics of Tokens, Computation, and Pricing in Foundation Models — https://arxiv.org/pdf/2606.24616
6. 36 氪：《一个 Token 是怎么「造」出来的？》（算力/基础设施/模型层成本结构的中文科普线索）— https://36kr.com/p/3954873173163392
7. a16z：Workday's Last Workday?（席位制、消费额度与 AI ARR 的采购创新讨论）— https://a16z.com/workdays-last-workday/
8. Bain & Company：What Is an AI-Native Enterprise?（专有数据、编码化工作流、学习飞轮）— https://www.bain.com/zh/insights/what-is-an-ai-native-enterprise/
9. 虎嗅/浦江科技评论：《从「用 AI」到「成为 AI 组织」》（YC/红杉、哈佛、麦肯锡、a16z、高盛等判定口径汇总）— https://www.huxiu.com/article/4904728.html
10. Intercom Pricing 与 Fin AI Agent outcomes（按「结果」计价的公开样本：每结果单价、结果定义与解决率）— https://www.intercom.com/pricing ；https://www.intercom.io/help/en/articles/8205718-fin-ai-agent-outcomes
11. YC：How to Build an AI-Native Services Company（服务化交付的自动化率、每任务成本、每客户人工复核小时数与方差风险）— https://www.ycombinator.com/library/Rk-how-to-build-an-ai-native-services-company

> 引用日期：2026-11-26（其中 10–11 为前期研究于 2026-11-18 核验的来源）。成本数字与比例随模型代际快速变化，写入正文前必须回到原始报告核对统计口径、时间与样本。

---

## 可认领任务

- [ ] T1：建立主流模型 API 价格历史表（输入/输出/缓存，按季度更新）
- [ ] T2：制作脱敏的「单场景 token 成本与 ROI 计算器」（表格/Notebook）
- [ ] T3：调研 3 家以上企业的 AI FinOps 实践与分摊方法
- [ ] T4：撰写「API vs 私有化」盈亏平衡模型与假设说明
- [ ] T5：收集按结果定价的真实合同/案例并分析风险分配
- [ ] T6：梳理 AI Native 企业单位经济指标清单与上市公司数据
