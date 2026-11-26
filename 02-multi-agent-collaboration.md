# 02 · 多 Agent 协同：10+ 自主 Agent 的运行机制

> 所属项目：**构建 AI 原生企业（Building the AI-Native Enterprise）**
> 模块状态：🟡 提纲共建中（欢迎补充架构图、开源实现与生产事故复盘）
> 最近更新：2026-11-26

---

## 本模块要回答的核心问题

1. 什么任务真的需要 10+ Agent 协同？单 Agent、固定工作流与多 Agent 的边界在哪里？
2. 主流协同拓扑（主管制、层级、并行、对等、联邦、混合网格）各自的成本、延迟与故障模式？
3. Agent 之间如何通信、发现彼此、传递上下文与交接任务（MCP / A2A 等协议）？
4. 长周期任务的状态、记忆、产物、幂等、重试与恢复如何保证？
5. 如何对 Agent 集群做权限控制、可观测、成本归因、质量评估与安全隔离？
6. 人如何与 Agent 团队协同：审批门、升级、责任界定与新岗位？

**边界**：本模块聚焦「多 Agent 系统的协同机制与生产治理」；场景盘点见 [01](./01-full-ai-business-landing.md)，成本测算见 [05](./05-first-principles-token-economy.md)，工具/平台选型见 [04](./04-frontier-tools-radar.md)。

---

## 建议提纲

### 1. 概念、适用边界与成本意识

- 1.1 定义：Agent、多 Agent 系统（MAS）、Agent 集群、数字员工团队
- 1.2 什么时候**不该**用多 Agent
  - 确定性流程、单次检索、低延迟/低成本要求、错误不可累积的场景
- 1.3 多 Agent 的固有代价
  - token 放大、延迟叠加、上下文丢失、错误级联、调试困难、行为不确定
- 1.4 决策清单：任务可分解性、子任务独立性、上下文隔离收益、失败容忍度

### 2. 协同架构与拓扑模式

- 2.1 集中主管制（Supervisor / Orchestrator-Worker）
  - 路由、任务分解、结果合成；瓶颈与单点风险
- 2.2 层级式（规划层 / 执行层）
- 2.3 并行扇出-聚合（Fan-out / Fan-in）与综合者模式
- 2.4 对等协作 / 辩论与互评（Debate、Critic、Red-team）
- 2.5 流水线与分工接力（Pipeline / Handoff）
- 2.6 事件驱动与编舞模式（Choreography、Pub/Sub）
- 2.7 联邦式 / 多团队自治网格（Federated Mesh）
- 2.8 人机混合：Human-in-the-loop 审批节点与升级路径
- 2.9 典型参考结构
  - 研究型：LeadResearcher + 并行子 Agent + 引用校验 Agent
  - 研发型：产品/架构/编码/测试/评审 Agent
  - 运营型：监测-决策-执行-审计闭环
- 2.10 选型决策树与模式组合（如「层级 + 集群内对等 + 关键节点人工审批」）

### 3. 通信协议、接口与互操作

- 3.1 协议分层
  - MCP：Agent ↔ 工具/数据/资源（纵向）
  - A2A：Agent ↔ Agent 的发现、委托与任务生命周期（横向）
  - 其他：ANP、AGNTCY、ACP、Coral 等进展跟踪与对比
- 3.2 Agent 能力描述：Agent Card / Skill 清单 / 认证方式
- 3.3 消息契约
  - 版本化 Schema、请求/响应/错误信封、幂等键、trace/correlation ID
- 3.4 任务语义
  - 同步/异步、长任务、流式进度、取消、超时、终态管理
- 3.5 交接设计（Handoff）
  - 上下文打包、责任转移、回退路径；把交接当作版本化 API
- 3.6 跨厂商、跨组织 Agent 互通的身份与信任问题

### 4. 上下文工程、记忆与状态管理

- 4.1 上下文窗口的经济学：哪些信息该进窗口、哪些放外部存储
- 4.2 上下文压缩、摘要、分段与检索
- 4.3 短期状态 vs 长期记忆；记忆写入的权限与质量控制
- 4.4 产物外置：子 Agent 直接写文件/对象存储，主 Agent 只收引用（避免「传话游戏」）
- 4.5 共享黑板 / 状态存储 / 事件日志
- 4.6 检查点、断点续跑、幂等、恰好一次/至少一次语义
- 4.7 上下文污染、提示注入在 Agent 间传播的防护

### 5. 规划、调度与可靠性工程

- 5.1 任务分解与动态重规划
- 5.2 DAG/工作流引擎与 Agent 自主决策的边界（确定性骨架 + 非确定性节点）
- 5.3 并发控制、资源配额、限流、优先级与租户隔离
- 5.4 预算护栏：单任务/单 Agent/单部门 token 与金额上限、熔断
- 5.5 重试、退避、超时、死信队列、降级与兜底
- 5.6 循环检测、最大步数、终止条件与「失控」kill switch
- 5.7 灰度、影子运行、回放与故障演练（Chaos）

### 6. 身份、权限、组织与人机协同

- 6.1 非人类身份：每个 Agent 独立身份、凭证保管、最小权限、委托链与可撤销
- 6.2 职责分离：发起、审批、执行、审计不能由同一 Agent 闭环
- 6.3 人工审批门设计：金额、风险、不可逆操作、对外发送
- 6.4 升级机制：置信度不足、冲突、异常、投诉时如何转人
- 6.5 人对 Agent 的管理界面：任务看板、干预、接管、绩效评价
- 6.6 新角色：Agent 产品经理、Agent 主管（Supervisor）、上下文工程师、Agent 治理/审计负责人
- 6.7 RACI：业务负责人、AI 平台、安全、法务、一线员工的责任划分

### 7. 可观测、评估与质量保障

- 7.1 全链路追踪：trace/span、工具调用、token、延迟、成本，兼容 OpenTelemetry/GenAI 语义约定
- 7.2 日志与不可篡改审计记录（谁授权、哪个模型、调用了什么、改了什么）
- 7.3 评估体系
  - 离线评测集、轨迹评估（Trajectory Eval）、结果评估、LLM-as-judge 的偏差
  - 在线指标：任务成功率、人工干预率、返工率、平均轮次、单位任务成本
- 7.4 漂移、回归与版本管理：Prompt/模型/工具变更的灰度与回滚
- 7.5 SLA/SLO 与容量规划
- 7.6 事故复盘：Agent 错误的分级、根因分析与改进项闭环

### 8. 安全、合规与风险

- 8.1 提示注入、越权工具调用、数据外泄、模型越狱
- 8.2 Agent 间合谋、错误级联、供应链风险（第三方 MCP Server/插件）
- 8.3 沙箱、网络隔离、密钥隔离、数据分类与脱敏
- 8.4 合规要求：可解释、可审计、数据驻留、行业监管（金融/医疗等）
- 8.5 伦理与劳资：责任界定、员工监控、岗位调整与沟通

### 9. 框架、平台与开源生态

> 建议维护一张持续更新的对比表（名称、语言、拓扑、状态管理、可观测、部署、License、适用规模）。

- 9.1 编排框架：LangGraph、CrewAI、AutoGen/AG2、Microsoft Agent Framework/Semantic Kernel、Google ADK、AWS Strands、LlamaIndex Workflows 等
- 9.2 Agent 平台/控制面：Agent 管理平台（AMP）、网关、模型路由、评测与观测工具
- 9.3 协议与基础设施：MCP 生态、A2A 实现、Agent 注册中心、消息/事件中间件
- 9.4 参考开源项目与企业公开架构复盘
- 9.5 自研 vs 组装 vs 采购的决策标准（联动 [04](./04-frontier-tools-radar.md)）

### 10. 待研究问题与可做的实验

- [ ] 10+ Agent 在真实业务流程中的成功率、人工干预率与成本结构基准
- [ ] 不同拓扑在同一任务集上的延迟、token、质量对比（可复现 Benchmark）
- [ ] 上下文外置（文件/记忆）相比全量回传的 token 节省与信息损失
- [ ] 主管 Agent 的路由错误率如何随子 Agent 数量变化？是否存在最优管理幅度？
- [ ] Agent 集群的可观测数据标准与成本归因模型
- [ ] 长周期任务（小时/天级）的状态一致性与恢复实践

### 11. 建议交付物

- 多 Agent 参考架构图（分行业/分规模）
- Agent 通信消息契约模板（JSON Schema）
- Agent 权限矩阵与审批门清单
- 上线前生产检查清单（可靠性/安全/成本/审计）
- 主流框架对比表与 POC 评分表

---

## 参考资料（初步收集，需核验）

1. Anthropic Engineering：How we built our multi-agent research system（Orchestrator-Worker、上下文管理、产物外置、token 占成本方差 80% 等经验）— https://www.anthropic.com/engineering/multi-agent-research-system
2. Anthropic Engineering：Effective context engineering for AI agents — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
3. Ciklum：AI Agent Orchestration: Architecture and Production Guide（五种编排类型对比、MCP 与 A2A 分工）— https://www.ciklum.com/ai-agent-orchestration-architecture-production-checklist/
4. AWS re:Post：re:Invent 2025 Agentic Architectures on AWS Serverless（MCP 域内、A2A 跨域、事件驱动解耦）— https://repost.aws/articles/AR9fNVsR75Q_KYE19tA9E2HQ/re-invent-2025-build-deploy-and-operate-agentic-architectures-on-aws-serverless
5. arXiv：The Orchestration of Multi-Agent Systems: Architectures, Protocols, and Enterprise Adoption — https://arxiv.org/html/2601.13671
6. Kore.ai：Best AI agent management platforms（AMP 六要素：身份、组件库、工具、看板、市场、可观测）— https://www.kore.ai/blog/best-ai-agent-management-platforms
7. CIOPages：AI Agent & Agentic AI Platforms 8 Vendors Compared（评估域权重：可观测、持久执行、协同、护栏）— https://www.ciopages.com/buyer-guides/ai-agent-orchestration
8. a16z：Big Ideas 2026 Part 2（协调层、Agent 主管/治理等新角色、System of Coordination）— https://a16z.com/newsletter/big-ideas-2026-part-2/
9. McKinsey：Is that AI agent worth it? Agentic economics（返工/验证约占 agentic 任务成本 60%、同任务成本可达 30 倍方差）— https://www.mckinsey.com/capabilities/quantumblack/our-insights/is-that-ai-agent-worth-it-agentic-economics-and-the-modern-operating-model

> 引用日期：2026-11-26。论文与厂商博客中的数据请回原文确认口径与样本。

---

## 可认领任务

- [ ] T1：搭建可复现的多 Agent 拓扑 Benchmark（同一业务任务、3 种以上架构）
- [ ] T2：整理 MCP vs A2A 协议中文对照与企业落地注意事项
- [ ] T3：编写「Agent 上线生产检查清单」v0.1
- [ ] T4：收集 5 个以上公开的多 Agent 生产事故/失败复盘
- [ ] T5：主流编排框架对比表（含 GitHub 活跃度、License、生产案例）
