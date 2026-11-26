# 07 · 营销 / 研发专线攻坚：两条核心业务线的专项作战提纲

> 所属项目：**构建 AI 原生企业（Building the AI-Native Enterprise）**
> 模块状态：🟡 提纲共建中（欢迎一线同学补充真实痛点、指标与战役复盘）
> 最近更新：2026-11-26

---

## 本模块要回答的核心问题

1. 营销获客与产品研发两条业务线，各自最值得集中资源攻克的 AI 场景是什么？
2. 如何组建跨部门专项组，用 8–12 周打出可量化战果，并沉淀为可复制打法？
3. 营销侧：从内容生产到投放、线索、转化、留存的全链路，哪些环节能形成「实验-数据-迭代」的自主闭环？
4. 研发侧：AI 对需求、编码、评审、测试、发布、运维的真实影响如何？为什么「代码变快」不等于「交付变好」？
5. 两条专线需要哪些数据底座、工具链、评测体系、风险控制与组织机制？

**边界**：本模块是业务作战视角；全量场景方法见 [01](./01-full-ai-business-landing.md)，工具选型见 [04](./04-frontier-tools-radar.md)，多 Agent 架构见 [02](./02-multi-agent-collaboration.md)，行业标杆见 [06](./06-global-benchmarks.md)。

---

## 第 0 部分：专项组通用作战机制

### 0.1 立项与目标

- 选定一条业务线、一个端到端流程、一个北极星指标与 2–3 个护栏指标
- 明确基线、目标值、统计口径、周期（建议 8–12 周一个战役）
- 界定范围：哪些系统可读写、哪些动作必须人工审批、预算上限

### 0.2 组队方式

- 业务 owner（对结果负责）+ 一线骨干 + AI/数据工程师 + 产品/设计 + IT/安全/法务接口人
- 管理层 sponsors：资源协调、跨部门冲突裁决
- 与 AI CoE/平台团队的分工：专线做场景与结果，平台提供通用能力（联动 [03](./03-best-practices-knowledge-sharing.md)）

### 0.3 作战节奏

- 第 1–2 周：流程走查、数据与基线、场景排序、快速验证
- 第 3–6 周：MVP 上线、灰度、每日数据复盘
- 第 7–10 周：扩量、集成、自动化与稳定性
- 第 11–12 周：验收、ROI 核算、SOP/资产沉淀、下一期规划
- 周会模板：指标变化、实验清单、阻塞与风险、下周动作

### 0.4 攻坚看板与复盘

- 场景看板：想法 → 验证中 → 灰度 → 上线 → 规模化/淘汰
- 复盘结构：目标 vs 结果、做对/做错、数据证据、可复用资产、遗留问题
- 战役结束输出：业务报告 + 可复用模板 + 工具/采购建议 + 下一期路线

---

# A. 营销获客专线

## A1. 营销全链路地图与痛点盘点

- A1.1 链路拆解
  - 市场洞察 → 品牌策略 → 内容生产 → 投放获客 → 线索培育 → 销售转化 → 客户运营/复购 → 口碑与推荐
- A1.2 每个环节的现状问题
  - 产能、周期、成本、一致性、数据打通、归因、线索质量、转化流失
- A1.3 数据底座检查
  - 埋点、CDP/CRM、内容资产、广告账户、私域/邮件、归因模型、指标口径

## A2. 高价值场景清单（按链路）

- A2.1 洞察与策略
  - 市场/竞品/舆情监测、用户声音分析（评论/客服/社媒）、人群洞察、选题与关键词/GEO（生成式引擎优化）
- A2.2 内容供应链
  - 文案/图片/视频/多语言本地化批量生产、品牌一致性校验、素材版本管理、合规审核
  - 从 Brief 到多渠道尺寸适配的自动化流水线
- A2.3 广告投放与创意实验
  - 创意生成与 A/B 测试、动态素材、智能出价配合、预算分配、异常监控
  - 自主实验闭环：读数据 → 生成假设 → 上线实验 → 关停/扩量（Agentic Marketing）
- A2.4 线索与销售协同
  - 线索清洗、打分、 enrichment、SDR 外呼/邮件、会议预约、销售话术与客户摘要
- A2.5 转化与客户运营
  - 个性化推荐、对话式商务/导购、智能客服与催付、私域内容、生命周期触达、流失预警
- A2.6 归因与经营分析
  - 多触点归因、投放 ROI/ROAS、CAC/LTV、漏斗分析、自动周报与异常解释

## A3. 营销 Agent 与系统架构

- A3.1 营销数据层：统一客户 ID、实时行为、内容标签、实验数据
- A3.2 Agent 分工（可参考 [02](./02-multi-agent-collaboration.md)）
  - 洞察 Agent、内容 Agent、投放 Agent、线索评分 Agent、SDR Agent、分析 Agent、合规审核 Agent
- A3.3 与广告平台、CRM、CDP、邮件/私域工具的连接与写权限控制
- A3.4 人工审批边界：对外发布、预算调整、价格/承诺、合同相关表述

## A4. 品牌、合规与风险

- A4.1 品牌资产：话术库、禁用词、视觉规范、品牌上下文/知识库
- A4.2 广告法与平台规则：虚假宣传、绝对化用语、医疗/金融等敏感行业限制
- A4.3 版权、肖像、音乐与素材授权；AI 生成内容标识要求
- A4.4 数据合规：个人信息、营销同意、退订、跨境传输
- A4.5 幻觉风险：错误产品参数、价格、承诺；发布前事实校验与留痕

## A5. 指标体系与实验方法

- A5.1 北极星与过程指标
  - 获客成本（CAC）、有效线索率、转化率、ROAS、LTV/CAC、投放周期、内容产能、实验速度
- A5.2 实验设计
  - 对照组、样本量、显著性、实验周期、避免提前偷看；增量度量（Geo/Holdout）
- A5.3 防止虚荣指标：曝光/点击不等于收入；与 CRM 成交数据闭环
- A5.4 成本口径：工具/token、广告花费、人力、外包素材（联动 [05](./05-first-principles-token-economy.md)）

## A6. 营销专线待研究问题

- [ ] 内容规模化后，品牌一致性与转化率如何变化？最优人机分工？
- [ ] 自主投放 Agent 在预算调整上的安全边界与事故回滚机制？
- [ ] GEO/AI 搜索流量对传统 SEO 与获客成本的影响如何量化？
- [ ] AI SDR 的有效触达率、投诉率与成交贡献的真实区间？
- [ ] 营销数据底座不完善时，最小可用埋点与指标闭环怎么建？

---

# B. 产品研发专线

## B1. 研发全生命周期地图

- B1.1 需求与规划：用户反馈、竞品、PRD、需求拆解、估时与优先级
- B1.2 设计与原型：交互、视觉、设计稿转代码、可用性测试
- B1.3 编码与重构：代码生成、代码解释、迁移升级、单元测试、文档
- B1.4 代码评审与质量：Review 辅助、静态扫描、安全漏洞、技术债
- B1.5 测试与质量保障：用例生成、自动化测试、回归、缺陷定位
- B1.6 CI/CD 与发布：流水线、发布检查、灰度、回滚
- B1.7 运维与支持：告警分析、故障定位、On-call 助手、知识库、工单处理
- B1.8 研发管理：度量、周报、风险预警、项目协同

## B2. 关键证据：个体效率 ≠ 系统交付

- B2.1 DORA 系列研究的核心发现（写入正文前核验最新年份与口径）
  - AI 广泛使用与开发者心流、满意度、个人产出正相关
  - 早期数据中 AI 采用与交付吞吐、稳定性呈负相关；2025 年报告显示吞吐关系改善、稳定性仍承压
  - 「批量变大」、评审瓶颈、测试不足、紧耦合架构可能抵消编码提速
  - AI 是放大器：健康的流程、测试与反馈环受益，混乱流程被放大
- B2.2 对专项组的含义
  - 不能只考核代码生成量/采纳率；要看端到端周期、变更失败率、缺陷、恢复时间
  - 提速前先补：小批量、自动化测试、CI、代码评审能力、架构解耦

## B3. Agentic SDLC：从助手到多 Agent 协作

- B3.1 需求到规格：需求澄清、验收标准、任务拆解 Agent
- B3.2 实现与验证：编码 Agent + 测试 Agent + 评审 Agent 的分工（架构见 [02](./02-multi-agent-collaboration.md)）
- B3.3 规范驱动开发（Spec-driven）：规格、计划、任务、验证的可追溯链
- B3.4 长任务管理：上下文、仓库索引、产物外置、断点续跑、权限隔离
- B3.5 质量门禁：覆盖率、安全扫描、评测集、人工评审、可回滚发布
- B3.6 研发知识库：代码地图、架构决策记录（ADR）、故障复盘、业务术语

## B4. 研发效能度量

- B4.1 DORA 四指标（部署频率、变更前置时间、变更失败率、恢复时间）
- B4.2 补充指标
  - 评审等待与时长、PR 大小、缺陷密度、逃逸缺陷、测试覆盖率、技术债、AI 采纳率与返工率
- B4.3 避免古德哈特定律：指标用于改进而非简单考核个人
- B4.4 成本指标：token/算力成本、每需求/每 PR 成本（联动 [05](./05-first-principles-token-economy.md)）

## B5. 工程风险与治理

- B5.1 代码安全：密钥泄露、依赖与供应链、许可证合规、漏洞引入
- B5.2 质量风险：幻觉 API、重复代码、虚假测试、文档与实现不一致
- B5.3 数据与隐私：代码库访问范围、生产数据脱敏、模型供应商条款
- B5.4 权限与审计：Agent 对仓库/CI/生产环境的最小权限、高危操作审批
- B5.5 知识沉淀：避免关键知识只存在于对话记录；回写仓库与文档（联动 [03](./03-best-practices-knowledge-sharing.md)）

## B6. 研发专线待研究问题

- [ ] 在真实代码库中，AI 对端到端交付周期与缺陷率的净影响（需对照实验）？
- [ ] PR 合理批量大小、评审负载与质量的关系如何随 AI 生成变化？
- [ ] 测试与评审环节需要增加多少人力/Agent 投入才能匹配代码产出速度？
- [ ] 多 Agent 自主完成「需求-代码-测试-修复」的成功率、人工干预点与成本？
- [ ] 遗留系统、紧耦合架构的团队应按什么顺序补课？

---

# C. 两条专线的协同与共性沉淀

## C1. 共享能力

- 统一数据与指标平台、Agent 网关与权限、知识库、评测体系、成本看板
- 营销与研发的需求联动：客户反馈 → 需求池 → 迭代交付 → 发布沟通的闭环

## C2. 人才与组织

- 业务人员的 Agent 素养、工程师的业务理解、产品经理的 Agent 设计能力
- 专项组与日常部门的关系：战役结束后如何避免「人走政息」

## C3. 资产复用

- 每条专线沉淀：场景清单、SOP、Prompt/Agent/工作流、评测集、数据看板、培训材料
- 经 CoE 评审后进入内部资产库（联动 [03](./03-best-practices-knowledge-sharing.md)）

---

## 参考资料（初步收集，需核验）

1. DORA：2025 State of AI-assisted Software Development 发布说明（Google Cloud）— https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
2. DORA：Impact of Generative AI in Software Development（个体体验与交付绩效悖论）— https://dora.dev/ai/gen-ai-report/report/
3. DORA：Balancing AI tensions（评审瓶颈、大批量变更与代码质量讨论）— https://dora.dev/insights/balancing-ai-tensions/
4. IBM Think：AI Agent Use Cases（营销与软件研发场景综述）— https://www.ibm.com/think/topics/ai-agent-use-cases
5. Berkeley/CMR：From Novelty to Autopilot — How Generative AI Is Reshaping Marketing（数据基础、AI 分析师、活动编排三阶段）— https://cmr-mig.berkeley.edu/assets/documents/pdf/2025-11-from-novelty-to-autopilot-how-generative-ai-is-reshaping-marketing.pdf
6. Adobe News：Agentic AI for the Content Supply Chain（品牌上下文、MCP/A2A、内容供应链编排）— https://news.adobe.com/news/2026/11/adobe-agentic-ai-content-supply-chain
7. Adobe for Business：Lumen 内容供应链案例（工作流提速、素材生产工时等厂商口径，需核验）— https://business.adobe.com/customer-success-stories/lumen.html
8. Humblytics：The Complete Guide to Agentic Marketing（自主实验闭环与营销数据层实践，博客观点需甄别）— https://humblytics.com/blog/the-complete-guide-to-agentic-marketing
9. Master of Code：Generative AI Trends（营销采用率与价值分布的二手汇编，引用前回原始报告）— https://masterofcode.com/blog/generative-ai-trends
10. 证券日报/今日头条：2026 AI·营销大会与企业级 Marketing Agent 讨论 — http://m.toutiao.com/group/7712440612288594441/
11. OpenAI：AI 应用场景识别与规模化指南 — https://openai.com/zh-Hans-CN/business/guides-and-resources/identifying-and-scaling-ai-use-cases/
12. Aggarwal 等：《GEO: Generative Engine Optimization》，KDD 2024（引用/引文等文本增强对生成式引擎可见度的影响）— https://arxiv.org/pdf/2311.09735
13. McKinsey：The future of B2B sales: How growth champions rewire their playbooks with AI（信号驱动编排、AI SDR 与高增长销售实践）— https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/the-future-of-b2b-sales-how-growth-champions-rewire-their-playbooks-with-ai
14. Anthropic：Running an AI-native engineering org（评审瓶颈迁移、JIT 规划、新人上手/PR 周期/AI 提交占比）— https://claude.com/blog/running-an-ai-native-engineering-org
15. Intercom：Transformation in action — automate customer service（自用客服自动化与需求增长吸收，厂商一手口径）— https://www.intercom.com/blog/automate-customer-service-while-improving-customer-experience/

> 引用日期：2026-11-26（其中 12–15 为前期研究于 2026-11-18 核验的来源）。营销与研发领域的厂商数据、效率百分比和案例效果存在选择性披露，写入正文前需核对原始样本、口径与时间；AI SDR 类「全自动外呼」同时存在失效与弃用的反面证据，应与正面案例并列呈现。

---

## 可认领任务

- [ ] T1：营销全链路场景盘点表（含指标、数据源、系统、负责人）
- [ ] T2：设计 8–12 周营销战役模板（目标、实验、预算、风险审批）
- [ ] T3：研发效能基线调研方案（DORA 四指标 + 评审/缺陷/成本）
- [ ] T4：整理 Agentic SDLC 开源工具链与参考架构
- [ ] T5：收集营销/研发各 5 个有对照数据的真实战役案例
- [ ] T6：编写对外内容合规与品牌安全检查清单
