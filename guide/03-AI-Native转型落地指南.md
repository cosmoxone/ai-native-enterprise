# AI Native 转型落地指南（v1.0 全章稿）

> 文档版本：v1.0 | 日期：2026-12-12 | 状态：**全章稿**（18 章全部完成；附录 A–D 完整版待出，最小模板已随章携带）
> 读者：中小型公司（10–200 人）与创业公司的创始人 / 业务负责人 / 新业务操盘手
> 提纲权威源：[42-AI-Native转型落地指南提纲](42-AI-Native转型落地指南提纲.md)（v1.4，18 章）；通俗版见 [45-大白话版提纲](45-AI-Native转型落地指南-大白话版提纲.md)；YC 素材深读见 [43-YC综述](43-YC-AI-Native公司方法论综述.md)
> 体例：每章＝**判据**（怎么判断）＋**工具**（表/模板/命令）＋**红线**（做错就翻车）＋案例（三态标注）
> 口径：〔材料〕=一手原文；〔厂商〕=供应商/公司自述待验证；〔推断〕=本书作者推断；〔待测〕=需读者自测回填。**所有外部数字不充当你的基线。**

---

## 阅读地图（v1.4 结构 × 本稿状态：18 章全部完成）

| 部 | 章 | 标题 | 本稿 |
|---|---|---|---|
| 一 认知 | **1** | **AI Native 公司是什么、不是什么** | ✅ v1.0 |
| | **2** | **你在哪一格：自评与选路** | ✅ v1.0 |
| 二 选点与经济 | **3** | **从一条单据、一个闭环开始** | ✅ |
| | **4** | **先算账：AI 运营杠杆与方差** | ✅ |
| 三 重设计 | **5** | **把流程拆了重装：outcome-backward 五步** | ✅ v0.2 |
| | **6** | **人机边界与护栏** | ✅ v0.2 |
| | **7** | **把公司写成文件：skills、resolver、规则** | ✅ v1.0 |
| 四 基础设施与使用 | **8** | **AI Native 基础设施怎么建（含多 Agent 协同）** | ✅ 新增 |
| | **9** | **团队与个人怎么用这套基础设施** | ✅ 新增 |
| 五 闭环与验证 | **10** | **让公司可查询：记录一切＋记忆卫生** | ✅ v0.3 |
| | **11** | **自改进 loop 的五层架构** | ✅ v0.3 |
| | **12** | **断言先行与四层核验** | ✅ |
| 六 组织与演进 | **13** | **组织重排：IC＋DRI，人在边缘** | ✅ v1.0 |
| | **14** | **档位制与非均衡演进** | ✅ v1.0 |
| | **15** | **90 天节奏与复利** | ✅ v1.0 |
| 七 领域路线图 | **16** | **营销领域行动路线图与参考案例** | ✅ 新增 |
| | **17** | **研发领域行动路线图与参考案例** | ✅ 新增 |
| 八 风险 | **18** | **十三种死法与诚实声明** | ✅ v1.0 |

**配套可执行附件**：`fde5` skill（分析前半程，含 W6 可选扩展）＋`ai-native-poc` skill（方案/PoC/核验后半程）＋W6 方法包 `prototype/fde5/prompts/w6_ai_native_process.md`（已建，与第 5/6/11/12 章同源）＋附录模板包（完整版待出）。本书主张"跑完一遍自己那张单据"，而非读完。

---

# 第 1 章　AI Native 公司是什么、不是什么

## 1.1 判据：四范式梯度——你在哪一档

〔材料 docs/40 综合归纳〕AI 与流程的关系分四档，**前三档都是"AI 当工具"，只有第四档是 AI-native**：

| 范式 | 流程与 AI 的关系 | 典型产物 | 远海对应 |
|---|---|---|---|
| RPA | 机器人模拟人在旧系统上的操作 | 录制式自动化 | 无（未走此路，正确） |
| 工作流自动化 | 固定规则编排，无智能 | n8n/Dify 传统 flow | 工具选型底座选项 |
| AI-enhanced | 旧流程不变，人力环节嵌 AI 辅助 | AI 初稿＋人审（copilot） | 客户现方案（五抓手） |
| **AI-native** | **按 AI 能力边界重设计流程本身** | 流程＝agent 编排＋人只做判断/治理 | 本项目目标态 |

**本质判据**〔材料 multiplierai〕：从结果（outcome）倒推流程，而不是在既有流程上逐步嵌入 AI。"把十步中最忙的一步提速一倍"不是转型；"问这十步里哪几步根本不该存在"才是。

## 1.2 判据：开环 vs 闭环（控制论）

〔材料 Diana Hu〕旧公司是开环系统：做决定→执行→不系统地度量结果、不调整流程——"Open loops are inherently lossy"（信息有损）。闭环系统自我调节：持续监控输出、调整流程以逼近目标。**AI-native 公司＝每个重要流程都被一个智能闭环捕获**：捕获信息→喂回智能系统→流程随时间改进。
〔材料 Blomfield〕公司＝"a set of recursive, self-improving AI loops"；人不再是信息上下传的导体（罗马军团式层级的存在理由），而是守在边缘（第 13 章）。

## 1.3 AI 是操作系统，不是工具

〔材料 Diana Hu〕"It should not be a tool your company just uses. It should be the operating system your company runs on. Every workflow, every decision, and every process should flow through an intelligent layer that is constantly learning and improving."
**目标态一句话**〔材料 Blomfield Paris〕：公司大脑（全部数据 legible）＋一堆互相强化的 loop＋**人在边缘**——"where this intelligence makes contact with reality"：新情境、伦理、高利害、信任、谈判。

## 1.4 不是什么（反定义清单）

- **copilot 加满≠native**：每个岗位配 AI 助手仍是 AI-enhanced——流程没变，只是人干得快一点〔材料 Blomfield："adding a more powerful engine onto the old way of working"〕。
- **买工具≠转型**：采购清单不是路线图；没有重设计，工具只是更快的旧流程。
- **自动化≠native**：先简化再自动化（第 5 章）；automated mess 是更快的混乱。
- **无人化≠native**：判断点留人是设计不是落后（第 6 章）；"慢是设计"。

**五学派一张图**（本书的合成）：

| 学派 | 回答的问题 | 本书取其 |
|---|---|---|
| YC（Diana/Blomfield/Garry/Warren） | 目标态长什么样 | 闭环＋大脑＋边缘的人；经济账；组织即文件 |
| Anthropic/OpenAI 正典 | 工程上怎么搭 | workflow/agent 判据、五模式、护栏七类 |
| Eraneos/multiplierai/unite.ai | 流程怎么拆 | outcome-backward、13 积木、维度压缩、handoff |
| O'Reilly/StrongDM/gstack/Dashly | 基础设施与领域证据 | 六层栈、software factory 阶梯、eval-and-delete、案例 |
| 本项目（远海＋两 skill） | 存量公司怎么走过去 | 档位制、断言先行、四层核验、单据即契约 |

## 1.5 判据：三问自测

① 你睡觉时，公司有没有任何一个环节在自己变好？② 新来的 agent 不问人，能否答出"这类事在我们公司怎么办"？③ 你的人在判断点上，还是在传送带上（搬信息、传话、抄数）？三问全否＝还在第三档以下。

## 1.6 案例

〔材料 远海〕客户现方案五抓手＝AI-enhanced；本书路径＝双轴命题"以 AI-native 为目标、从 AI-enhanced 落地出发"（第 2/14 章），不推翻既有基线。
〔厂商/二手〕Chesky（Airbnb）：CEO 个人 AI brain（1.8 万份 Keynote＋5 万份文档语料化）、会议减半、60% 代码 AI 写——知识语料化是流程重构的上层杠杆（TechCrunch 访谈转述，数字待验证）。
〔讲者估计〕Emergent（YC S24）：公开发布到九位数营收八个月〔Garry〕；"人均营收比 18 个月前高约 5×"〔Blomfield〕——**均为讲者估计，不充当你的基线**（第 18 章诚实声明）。

## 1.7 本章红线

- 把"给每个岗位配 copilot"当成转型战略＝天花板锁死在 AI-enhanced。
- 跳过"流程该不该存在"直接问"AI 能不能干"＝automated mess 预备役。
- 拿讲者倍数当自己的商业计划输入＝成绩单污染从第一天开始。

---

# 第 2 章　你在哪一格：自评与选路

## 2.1 工具：L0–L4 自评表（与第 9 章 adoption ladder 同一把尺）

| 级 | 形态 | 过闸判据（达到才算在这一格） |
|---|---|---|
| L0 | 个人零散用 AI | 有人日常用，但无共享资产 |
| L1 | 共享 library | 团队书架存在＋有 librarian＋来源字段必填 |
| L2 | 共享 skills＋resolver | 说明书库＋路由表＋trigger evaluation 每月复跑 |
| L3 | 流程闭环＋gate | 至少一条单据流五层齐备（第 11 章）＋断言集＋留痕可回放 |
| L4 | 夜间自改进 loop | 监控 agent 夜间提修复提案＋人审门禁＋采纳率有数 |

**打分纪律**：按"实际运行且有证据"打分，不按"买了/规划了"打分；每格写一句证据（文件路径/日志/数字）。

## 2.2 Blomfield 之问（存量公司创始人的必答题）

〔材料 Blomfield〕"If you were building your company today, would you start it in this shape? For most of you, you're small enough to build it right. And so I don't think you have any excuse."
**本书解读**〔推断〕：10–200 人的公司小到"改得动"——这正是本书读者相对大公司的优势位。问题不是"要不要转型"，是"你敢不敢按目标态重新回答'公司该长什么样'"。

## 2.3 两条路：新建 vs 存量

**新建公司/新业务**：无包袱是结构性优势〔材料 Diana〕——第一天就按目标态长（默认 S0，第 14 章）；不要先复制旧公司的流程再"以后改"。
**存量公司三选项**：
| 选项 | 做法 | 适用 | 风险 |
|---|---|---|---|
| 逐段置换 | 选一条单据流重设计，过闸再扩（第 3/14 章） | 大多数中小公司的主路径 | 慢，但每步可验收 |
| skunkworks | 独立小队从零建 AI-native 系统，与核心业务隔离〔材料 Diana，Mutiny 例〕 | 核心流程动不得、但有创新余量 | 小队成果与主业整合是第二道坎 |
| 绞杀者 | 新系统旁路生长，逐模块接管，旧模块退役（第 14 章四处置） | 老系统深度耦合 | 双轨期数据一致性成本 |

〔材料 Diana〕大公司难在"every change to their core processes risks breaking something that already works"；创业公司没有这个约束——**这是要主动利用的优势，不是要弥补的劣势**。

## 2.4 工具：选路决策树（文本版）

```
你是新建公司/新业务吗？
├─ 是 → 默认 S0 第一天 native；直接进第 3 章选单据
└─ 否（存量）→ 核心流程动得动吗？
   ├─ 动得动 → 逐段置换：第 3 章五问选点 → 第 5 章重设计 → 第 14 章定档
   ├─ 动不得但有创新余量 → skunkworks 独立小队（成果整合计划先写好）
   └─ 老系统深耦合 → 绞杀者：第 14 章四处置盘点 → 旁路 → 半主循环 → 主循环
共同前置：L0–L4 自评定位 → 第 4 章算账 → 90 天工作簿（第 15 章）
```

## 2.5 案例

〔材料 远海〕三阶段演进＝逐段置换的完整样本：Phase 1（0–1 月）AI-enhanced 版照基线跑＋handoff 度量增补；Phase 2（1–3 月）统一入口/自动化/三 agent 编排/结构化交接；Phase 3（3 月＋）谈判辅助/服务线同构重设计/知识语料化。**每阶段验收＝判定三条＋handoff 里程碑（Phase2≤5、Phase3≤3，建议值）**——目标态设计不改变当前执行节奏，这是存量转型的关键纪律。

## 2.6 本章红线

- 新建公司抄存量公司的渐进路径＝浪费无包袱优势。
- 存量公司一把梭＝业务停摆（第 18 章死法 11）。
- 自评按"规划"打分＝自欺；永远停在 L0 攒工具＝没有资产复利。

---

# 第 3 章　从一条单据、一个闭环开始

## 3.1 为什么是"一条单据"而不是"一个部门"

部门是组织视角，单据是价值视角。一张单据（订单/报价/工单/理赔/return）天然携带：客户、钱、交接、异常、结果——**AI-native 程度的所有度量都能挂在它上面**（handoff 计数、cycle time、variance、单件成本）。选部门会让你陷入"给每个岗位配 copilot"的 AI-enhanced 陷阱；选单据逼你回答"这张单据从进到出，哪些步骤根本不该存在"。

〔材料〕multiplierai：任务级提速不等于系统级收益——把十步中最忙的一步提速一倍，若它不是主约束，整体改善有限；瓶颈只搬家不消失。
〔材料〕Blomfield：human-as-gating-mechanism 是 AI-enhanced 的天花板——agent 卡住回来等你，你睡觉系统就停。选闭环而非选岗位，就是为了拆掉这个天花板。

## 3.2 判据：候选流程五问（存量转型）

| # | 判据 | 过关信号 | 不过关的后果 |
|---|---|---|---|
| 1 | 结果可读 | 产出是具体物件（报价单/对账表/回复稿），能被人一眼判好坏 | 无法写断言→无法验收 |
| 2 | 规则可述 | 老员工能把"怎么算合格"讲成规则或例子 | 隐藏变异→AI 规模化复制不一致 |
| 3 | 重复执行 | 每周≥数十次同型处理 | 摊薄不了建设成本 |
| 4 | 错误代价可承受 | 错了可回滚/可补救/不对外承诺 | 一次事故毁掉全部信任 |
| 5 | 有历史样本 | 能拿出 20+ 真实历史单据（含异常） | 断言集与基线无从建 |

**加选信号**〔材料 unite.ai〕：跨部门、审批/交接过多、依赖邮件/表格、系统碎片、返工频繁、员工对例行任务挫败——摩擦越大，重设计回报越大。
**反选**：不要从"办公提效"（无单据、无结果物）或"战略平台"（无单件经济账）入手；不要从最面向客户的高风险环节入手（那是 S2 偏后段）。

## 3.3 判据：新业务选市场四特征（创业/新业务操盘手）

〔材料 Warren〕① **low trust**：工作本就外包、客户只认结果→你替代 vendor 而非改变客户行为；② **low judgment at task level**：拆块后多数步骤可自动化、判断集中少数点；③ **high intelligence threshold**：整体够难，需"模型＋人"才能交付被接受的结果；④ **regulation can be good**：监管抬高门槛＝护城河。
**两个测试**：Sam Altman test（模型变强你变强还是被商品化？）；honesty check（留人是真判断还是补产品缺口？）。避开设备与现场劳动（软件毛利数学不适用）。

## 3.4 红线场景清单（永远留人）

对外承诺与发送、付款与资金动作、法律责任判定、谈判与定价让步、高共情/高情绪服务补救、伦理与新情境裁定。〔材料〕远海 J1–J4 判断点设计；Warren"判断集中少数点"；Blomfield"人在边缘"。**红线不是落后，是设计。**

## 3.5 工具：选点打分表（模板）

```
候选单据：______   评估人：______   日期：______
五问打分（0/1/2）：结果可读__ 规则可述__ 重复__ 代价可承受__ 历史样本__  合计__/10
摩擦信号（勾选数）：跨部门__ 交接多__ 邮件表格__ 系统碎__ 返工__ 挫败__  /6
红线接触面：列出本单据触碰的红线场景______（任一不可留人→淘汰）
基线四数（待测）：handoff/单__ cycle time__ 错误率__ 单件成本__
档位初判：S0 新建无包袱 / S1 快车道 / S2 标准 / S3 储备（见第 14 章）
结论：入选 / 备选 / 淘汰；理由一句话______
```

## 3.6 案例

〔材料〕远海国际销售线：选"询价单→成团"而非"销售部提效"；AS-IS handoff 约 10–11/单，目标 Phase2≤5、Phase3≤3；红线＝毛利红线审批＋对外发送永远人工。
〔厂商〕Tranio（房产经纪，客单 €400K–1.5M）：选 inbound  qualification 单据流——高意向买家/经纪人/早期研究者在 analytics 里长得一样，SDR 时间浪费在不会转化的线索上；改造后访客→线索转化翻倍、MQL +50%、76% Zoom 预约由 agent 驱动、贡献 20% 成交（Dashly 自述，待验证）。**启示：选"信息不对称最大、人工分拣最贵"的那张单据。**

## 3.7 本章红线

- 红线场景不可留人→淘汰该候选，不要"先上再说"。
- 没有 20 条历史样本就不要开工（断言集与基线都建不起来）。
- 不要把"选了单据"当成"可以跳过第 4 章算账"。

---

# 第 4 章　先算账：AI 运营杠杆与方差

## 4.1 判据：单件经济账先于一切建设

〔材料 Warren〕服务公司生死在 P&L：**COGS 三件套＝模型成本＋托管成本＋human-in-loop**，每件套**一个数字、一条趋势线、一个 owner**。核心赌注＝**AI operating leverage**：产品越建，COGS 越低，毛利越接近软件水平（传统服务顶到约 30%，目标轨迹 50%+〔Warren 估计〕），而市场是软件的 2–3 倍。
**判据**：任何 loop/agent 立项前，先填单件经济账；零/负毛利 pilot 可以学习，**不能上瘾**（"deeply suspicious of zero margin pilots"）。

## 4.2 判据：variance 是生存级风险，不是质量指标

〔材料 Warren〕"Customers will fire you for variance faster than they will fire you for being a bit slower or a bit more expensive." 不一致→信任毁→churn。
**操作化定义**〔推断〕：同型单据在相同输入条件下，输出关键字段/结论的一致率。抽检法：每周抽 N=20 同型单，双人盲评关键字段一致率；**variance 超标＝停止扩面**（比 cycle time 超标更优先）。
〔材料〕multiplierai/Eraneos 同构：隐藏变异（地区政策差异、非官方审批路径、手工 override）是自动化失败主源；"标准流程只在纸面上标准"时先简化再自动化。

## 4.3 判据：throughput 与 cycle time 是产品指标

〔材料 Warren〕像盯 DAU 一样天天盯 throughput/cycle time；找瓶颈、为瓶颈而建；humans-in-loop 必须**非线性** scale（营收随人头线性涨＝结构性问题）。
〔材料〕Anthropic：多 agent≈聊天 15× token——**吞吐提升要用单件成本复核**，否则是烧钱买速度。

## 4.4 定价判据

| 方式 | 适用 | 风险 |
|---|---|---|
| per-unit（每单/每 return/每 claim） | 结果可计数 | 最清晰，首选 |
| outcome-based（按成交/按节省） | 结果可归因 | 激励对齐但难预测 |
| cost-plus | **禁** | 永久封死 upside |
| 直线降价 undercut | **禁** | 显得便宜低质 |

〔材料 Warren〕卖 outcomes 不卖 seats/tokens；**the pilot is the product**（前几个客户别过早标准化，用 pilot 找"AI 独特杠杆点"）；**early demand trap**：试点客户限量到"a small handful"，否则交付压垮→被迫人堆→产品建不出来。

## 4.5 build > buy

〔材料 Warren〕买现存服务公司加 AI"almost never works"：**你买不到 product-market fit**；legacy 的指标/招聘/绩效预期不因加 AI 改变；唯一像样理由＝快速拿监管牌照。〔推断〕对存量中小企业同构推论：**不要买"AI 转型套餐"式外包整体流程**，买的是组件与能力，流程主权留在自己手里。

## 4.6 工具：单件经济账模板（占位公式，数字待基线回填）

```
单据类型：______  计价方式：per-unit / outcome
售价 P = ______（待访谈/待测）
COGS/单 = 模型成本 m + 托管 h + 人工分钟数 t × 人力单价 w
  m = 平均 token/单 × 单价（含重试与 gate 开销，实测回填）
  h = 托管与工具订阅分摊/单
  t = 判断点人工分钟/单（handoff 计数 × 平均处理分钟）
毛利/单 = P − (m+h+t·w)；毛利率 = 毛利/P
趋势线 owner：m→____ h→____ t→____（每周更新）
variance 抽检：N=20/周，一致率阈值 ____%（低于即停扩面）
token 预算档：S0 实验档 __/月；S2 按单件成本封顶 __/单
结论：杠杆轨迹是否 believable（m+h 随产品建设下降？）______
```

## 4.7 成本锚：不要照抄 Dark Factory

〔材料〕StrongDM 规则："每工程师每天至少 $1,000 token，否则你的 software factory 还有改进空间"〔厂商自述〕。〔第三方〕Simon Willison 质疑：若等于每工程师月 +$20,000，这是商业模式问题；他个人 $200/月订阅已够实验各种 patterns（"but I'm not running a swarm of QA testers 24/7"）。
**本书立场**〔推断〕：中小公司从**个人锚**起步；只有当某 loop 的单件价值证明付得起 24/7 验证 swarm 时才升级预算。**token 预算按 loop 分级，任何 token 指标不进个人 KPI**〔材料 Blomfield：排行榜必被 game〕。

## 4.8 本章红线

- 没填单件经济账就立项＝赌运气。
- variance 抽检不做＝把信任当免费资源。
- 试点不限量＝early demand trap。
- 用 token 用量考核个人＝必被 game 且毁掉学习文化。

---

# 第 5 章　把流程拆了重装：outcome-backward 五步

## 5.1 判据：先简化，再自动化（顺序不可逆）

〔材料 multiplierai〕"把烂流程自动化只会得到自动化的烂流程"；Step3 明确要求**在自动化之前**删除冗余审批、合并重复复核、压缩不增值的串行步。〔材料 Eraneos〕旧流程是数十年增量堆叠（manual checks layered on manual checks）；AI-native 重设计＝**维度压缩**：把独立决策点/变量/交互数压到 agent 可可靠执行的程度。
**判据**：任何一步若"既不创造价值也不控制风险"→删除候选；若"只为补偿人类差异/组织边界而存在"→合并候选。**先问该不该存在，再问谁来执行。**

## 5.2 五步操作法（带远海完整走查）

**Step 1｜定结果与度量（从结果倒推）**
Outcome 句式："一条真实询价进入，到可签约成团，以最小人工参与完成——人只介入 N 个判断点＋异常路径，其余由 agent 链执行并留痕。"
度量表〔材料 远海 07〕：handoff/单 AS-IS 约 10–11（推算待基线验证）→目标≤3；方案出稿小时/单 较基线降≥30%；分级一致率≥85%；硬规则违反=0；周新增合格线索提升（待定版）。**度量对齐客户既有口径，不另起炉灶。**

**Step 2｜画现状＋浪费清单**
AS-IS 12 步：捞线索→经验分级→询价→澄清→改写方案(三稿)→手工核算→报价→红线审批→谈判→签约→交接 OP→行中。
浪费清单〔材料〕：WF-1 客户信息翻三处（无主数据）；WF-2 分级靠个人经验（规则未显性化）；WF-3 方案改三稿（无模板库+历史检索）；WF-4 价格资源两处维护手工核算（双源）；WF-5 交接靠人搬清单（上下文人工搬运）；WF-6 口头交接无留痕。
**纪律**：每条浪费标根因＋对应痛点原话；隐藏变异（地区差异/非官方审批/手工 override）必须在此暴露——"标准流程只在纸面标准"时先显性化规则。

**Step 3｜删/并/单源化（自动化之前）**
〔材料 远海 D1–D6〕D1 三源客户信息→单一客户主数据；D2 分级前移"入库即算"（规则引擎，人复核前 20%）；D3 方案+报价→一次生成的同源"可发方案包"；D4 价格/资源→价格库单一事实源（含汇率规则）；D5 交接清单=订单包自动渲染视图（结构化字段流转）；D6 改三稿→"一稿过"（AI 初稿+一次人审改）。
**不简化（保留）**：毛利红线审批、对外发送确认、谈判、异常裁定——**人的判断区不是浪费**。

**Step 4｜划人机边界**：见第 6 章 J 点方法（远海 J1–J4，常态路径只遇 3 处）。

**Step 5｜AI 承接段＝积木序列（TO-BE）**
〔材料 远海 T1–T15 摘要〕T1 Capture 多渠道统一入口→T2 Check 主数据匹配/去重（撞单→J4）→T3 Calculate 星级入库即算→T4 Check 澄清完备性（缺项→More-info，不进 T6）→T5 Route 品牌×目的地资源池→T6 Action 方案初稿（**orchestrator-workers：找资料/判价值/出稿三 agent**）→T7 Calculate 价格库取值+汇率→T8 Check **硬规则校验链（系统 gate，违反阻断不进人工）**→T9 Check→Confirm 毛利越线→J1→T10 Confirm **J2 终审+发送确认**→T11 Action 发送→J3 谈判→T12 Confirm→Action 合同→T13 Store 订单包落库→T14 Notify+Route 交接视图自动渲染→T15 Store 六字段日志+基线四数+handoff 计数。
**变更回环 E4**：客户变更→回 T6–T8 重算＋差异列示（evaluator-optimizer；内容哈希幂等防重复触发）。**异常 E2/E3**：缺价→转人工询价（不猜价）；撞单→J4 归属裁定。
Handoff 对照：10–11→常态 3（J1 仅越线触发）＋异常 1–2，降约 70%〔建议值，Phase2 验证〕。

**Step 6｜编排与护栏总装**：gate 位置/护栏七类/留痕见第 6 章；基础设施与多 agent 见第 8 章；loop 化见第 11 章。

## 5.3 积木语法与频次启发式（Eraneos）

核心 5：Multi-select／Check／Confirm／More-info／Action；扩展 8：Route-Assign／Wait-Hold／Notify／Capture-Input／Store-Update／Calculate-Transform／Exception-Escalate／End-Outcome。
**频次分析启发式**〔材料〕：Check 太多→AI/规则引擎自动化；More-info 循环太多→UX 重设计；Confirm 成瓶颈→委派或自动化潜力；Route/Assign 太多→简化交接；Wait/Hold 频繁→消除流程延迟。
**量化案例**〔材料 Eraneos〕：银行信用卡订购流程 **近 70 个决策节点→12 个积木**的 AI 驱动序列；业务团队可直接改积木指令。
**维度回潮监测**〔材料〕：跟踪每积木执行时间/异常率/AI 置信度；复杂性因特例/监管/新功能悄悄回潮时，在性能下降前干预。

## 5.4 工具

```
北极星一句话：任何一张[单据]进入公司到[Outcome]，由闭环执行并全程留痕，
人只出现在判断点[J 清单]，每单人工交接≤[N]，每环按[判定三条]可复算。
TIPOO 一页：Trigger__ Input__ Process(积木序列)__ Output__ Outcome__
浪费清单表：{编号 WF-n, 浪费描述, 根因, 痛点原话, 处置 D-n(删/并/单源/保留), 依据}
积木清单表：{序号 T-n, 积木类型, 内容, 执行者(系统/agent/人J-n/gateG), 工作流模式, 异常出口}
handoff 基线表：{单据号, AS-IS 人工节点列表, 计数, TO-BE 计数, 差异原因}（两周采集回填）
```

## 5.5 本章红线

- 先自动化后简化＝automated mess（更快的瓶颈/更快的错误）。
- 把判断点当浪费删掉＝事故与信任双毁（保留区是设计不是落后）。
- 拿纸面 SOP 当现状＝隐藏变异被规模化复制。
- 积木化后不监测回潮＝半年后回到 70 节点。

---

# 第 6 章　人机边界与护栏

## 6.1 判据：三条分界是同一条线

| 语言来源 | 机器侧 | 人侧 |
|---|---|---|
| multiplierai | deterministic（规则清晰/输入可预测/输出一致） | judgment-heavy（情境/权衡/谈判/模糊） |
| Garry Tan | deterministic space（算术/SQL/状态保存→代码+DB） | latent space（品味/判断/解读模糊请求→模型+markdown） |
| Anthropic | workflow（可预测步骤+gate） | agent（开放/步骤数不定/容错可承受） |

**误置失败例**〔材料 Garry〕：6000 人排座——"谁该认识谁"是判断（模型），但 800 座多维安排是**状态**（必须在 context 外）；把状态塞给模型＝几乎所有 agent 失败的根源。〔材料 远海〕计价/汇率/合计必须走价格库+代码（T7），**不让模型算钱**；模型只做检索/生成/分类。
**标注纪律**〔材料 multiplierai〕：在**流程级**而非岗位级标 deterministic/judgment/mixed——一个岗位常含两类工作。

## 6.2 J 点识别法（四维打分）

对每个候选人工点打分（0/1/2）：**错误代价**（不可逆/资金/法律/声誉）、**对外性**（是否对外承诺或发送）、**情感与信任**（共情/谈判/关系）、**规则外程度**（是否常需例外裁定）。合计≥6 或任一维=2 且涉对外/资金→设为 J 点（人）；其余交机器+gate。
〔材料 远海 J1–J4〕J1 毛利红线审批（销售主管；商业风险）；J2 对外发送确认（销售；硬规则 03 人审后发）；J3 谈判与合同条款（销售+客户；信任）；J4 异常裁定（撞单归属/缺价决策/超授权折扣；规则外升级）。**常态路径只遇 3 处（J1 仅越线触发）。**
〔材料 Blomfield〕销售对话"未来 20 年仍是人在场"；高利害/伦理/新情境留人。**"慢是设计，不是落后。"**

## 6.3 workflow vs agent 与五模式选择

**判据**〔材料 Anthropic〕：可预测/低成本/低延迟/高错误代价→workflow+gate；开放/步骤不定/容错可承受→agent。**先单 agent/单调用建基线**，不达标再按短板选模式〔材料 workflow patterns〕：
| 短板 | 模式 | 远海对应 |
|---|---|---|
| 顺序依赖、需中间校验 | prompt chaining＋gate | 询价→方案→报价链 |
| 类别差异大 | routing | 客户类型/品牌路由 |
| 独立子任务/需多视角 | parallelization（sectioning/voting） | 多目的地并行询价；护栏与主响应分离 |
| 动态分解委派 | orchestrator-workers | T6 找资料/判价值/出稿 |
| 迭代打磨有意义 | evaluator-optimizer | E4 变更回环；初稿-评审 |
**组合纪律**：模式可嵌套，但"不要因为可以就加并行"；每步定义回退/重试；延迟与成本约束决定 agent 数与迭代轮数。

## 6.4 gate 设计：硬规则是系统级，不是文档

〔材料 远海〕四条硬规则＝系统级 gate（真实事故沉淀）：来源可溯／价格库取值／禁推断／人审后发。**违反=阻断（blocked），不进入人工队列**——进人工队列＝queue 爆炸＋AI-alert fatigue〔材料 unite.ai〕。
**gate vs J 的区分**：gate=确定性零容忍校验（系统执行，0 容忍）；J=判断点（人执行，可权衡）。**gate 拦"不该发生"，J 裁"该怎么办"。**
gate 位置表〔材料 远海〕：T8 硬规则校验链（来源/价格库/禁推断）；T9 毛利越线→J1 送审；T10 J2 终审+发送确认（硬规则 03）。
〔材料 Blomfield Paris〕quality gate **优先对抗性第二模型/确定性检查，而非人**（"should not be a human in all but the most extreme cases"）：第二模型 code review、prompt-injection 检测、"是否在给金融建议"检测。**人只留极高风险点＝你睡觉系统仍能转。**

## 6.5 护栏七类 → 中小公司配置表（OpenAI）

| 类型 | 中小配置起点 | 升级触发 |
|---|---|---|
| 相关性分类器 | 偏题查询标记（客服/营销 agent） | 多场景共用入口 |
| 安全性分类器 | 越狱/注入检测（对外入口必装） | 任何 tool-call 暴露 |
| PII 过滤器 | 输出脱敏（客户/员工数据） | 涉监管数据 |
| 审核 | 有害/不当内容标记 | 对外内容生成 |
| **工具防护** | 每工具评级：只读vs写入/可逆性/账户权限/财务影响；高风险执行前暂停+上报 | 任何写入/资金工具 |
| 规则保护 | 黑名单/长度/正则（已知威胁） | 起步即装 |
| 输出验证 | 品牌口径/格式检查 | 对外发送前 |
**放置纪律**〔材料 O'Reilly〕：guard 在 **tool-call 层**而非 output 层——副作用发生后才拦就晚了。〔材料 Anthropic 上下文工程〕护栏与主响应**分离实例**（parallelization sectioning）比同调用兼顾更稳。

## 6.6 留痕：可回放是治理的物理载体

〔材料 远海〕六字段运行日志：时间/操作者/输入/输出/gate/卡点＋段标识；每单可完整回放（审计口径）。〔材料 multiplierai〕成熟治理＝决策权＋升级规则＋监控阈值＋**定期 process drift 复查**。〔推断〕任何对外可承诺的公司（不必 IPO）都需要回放能力：客户纠纷/监管问询/内部问责都靠它。

## 6.7 工具

```
J 点登记表：{编号 J-n, 判断点, 责任人, 四维打分, 为什么必须是人, 触发条件(常态/越线/异常)}
gate 配置表：{gate 编号, 位置 T-n, 硬规则原文, 校验实现(代码/规则引擎/对抗模型), 违反行为=blocked, 留痕字段}
护栏七类 checklist：每类 装/未装/owner__；工具风险分级表：{工具, 读写, 可逆, 权限, 财务影响, 评级, 前置检查}
留痕 schema：六字段＋段标识＋内容哈希（幂等键，sha256）
```

## 6.8 本章红线

- 审批写成文档而非 gate＝规范存在但系统不执行。
- gate 违反送人工队列＝queue 爆炸＋alert fatigue＋信任衰减。
- 让模型算钱/持状态＝误置计算边界的经典事故。
- 人审当默认 quality gate＝你睡觉系统就停（AI-enhanced 天花板）。
- 无留痕＝不可审计＝治理不成立（"AI 邻接"而非 AI-native）。

---

# 第 7 章　把公司写成文件：skills、resolver、规则

## 7.1 判据：组织即文件（四映射）

〔材料 Garry Tan〕"When you sit down with an agent tonight, you're not coding. You're managing a workforce made of markdown."

| 文件 | 组织对应物 | 含义 |
|---|---|---|
| skill file | 员工 | 一个能力、一份职责，写清楚到"新人能照做" |
| resolver table | 组织架构图 | 任务进来，路由到对应的说明书/人 |
| filing rules | 内部流程与合规 | 什么必须归档、怎么归档、什么不许做 |
| trigger evaluation | 路由的绩效考核 | 写职责不够，要**证明系统真的遵循** |

〔材料 Garry〕"A resolver is an org chart… before you ever incorporate anything, before you have a co-founder or a logo or a deck, you can already be running an organization. An organization of one plus your agents."——**一人公司＋agents 已经是一家"有组织架构"的公司**；中小公司同构：先把组织写成文件，再谈扩编。
〔材料〕GStack 架构的 punchline："It's mostly skill files plus a browser… Pages of English and a way to act on the world. **Markdown, not magic. Fat skills, thin harness.**"——厚说明书、薄编排框架（呼应第 8 章 L4 保持薄）。

## 7.2 skill 写作法：SOP→Skill 转换

**判据**：一份合格的 skill＝"聪明实习生第一天能照做"〔材料 Garry step3〕。一个能力一份文件，不写百科。
〔材料 superpowers writing-skills＋docs/40 §4.2〕SOP 十要素与 SKILL 结构高度同构，转换映射：

| SOP 要素 | SKILL 对应 |
|---|---|
| 目的/适用范围 | frontmatter description＋触发条件 |
| 角色与职责 | 角色段（做什么/不管什么） |
| 步骤 | 执行步骤（确定性步骤给代码/工具，判断步骤给规则与例子） |
| 异常处理 | 异常出口（缺数据→转人工不猜；越权→停问人） |
| 质量标准 | 验收断言（引用第 12 章编号） |

**写作纪律**〔材料 Anthropic 上下文工程〕：系统提示在"硬编码 if-else"与"含糊高层指引"之间取恰当高度；few-shot 策选多样规范示例，不穷举边缘案例。
〔材料 Garry〕连报税都可以是一份 skill—— staffing 问题从"每个职能招多少人"变成"**哪些流程能可靠运行、人还需要在哪里介入**"。

## 7.3 skillify-after-correction：纠正即资产

〔材料 Garry step3〕选你每周最讨厌的任务→用大白话讲给 agent（像给聪明朋友讲第一天上班）→**让它做错→纠正→每条规则、每个例外、每个"哦对了还有"全写进去**→"That page is now an employee. Run it."
**判据**："问两次＝失败"（§9.1）——同一个纠正出现第二次，登记为缺陷，当天写进 skill。
**反面**〔材料 Garry〕"A bad skill file encodes a bad process forever."——坏说明书把坏流程永久复利，所以必须配 **eval-and-delete**（第 12 章）：每月与裸模型对拍，不赢就删，删除进 ledger。

## 7.4 resolver＋trigger evaluation：路由要考试

〔材料 Garry essay〕路由决定本身需要评测："Does a request to change a test actually load the intended test instructions?"——他称之为 performance review，因为**写下来的职责不等于被遵循的职责**。
**实现要点**〔材料 essay 核注〕：essay 示例中路由写 `tests.md`、评测写 `test.md`——**实现必须让路由与检查共用同一个精确文件名**，否则评测形同虚设。完整 trigger evaluation 还要测"agent 能否把自然语言的改测试请求识别为 alter-test 类"（分类层＋加载层两段都测）。
**节奏**〔推断〕：路由评测用例集每月复跑（§9.5 resolver 公约）；新增 skill 必须同时新增路由用例，否则不许入库。

## 7.5 工具

```
职责页模板：{skill 名, 触发条件, 输入, 输出, 不管的事, 硬规则, 异常出口, 验收断言编号, owner, 版本}
skill 模板（SKILL.md）：frontmatter(name/description/触发词)＋角色＋步骤＋异常＋质量红线＋示例
resolver 表：{任务类型, 路由到(skill/人), 加载文件精确名, 评测用例编号}
trigger evaluation 清单：分类正确？__ 加载正确（文件名精确匹配）？__ 遵循职责（抽查输出）？__ 每月复跑日期__
skill 入库门禁：有断言？__ 有路由用例？__ 归属已定（个人/公司/混合，§9.4）？__
```

## 7.6 案例

〔材料 Garry〕个人 compendium skill：把三本传记约 1500 页压成一份可查询的职责文件——"厚说明书"的日常形态（43 号 §2.5）。
〔材料 YC〕finance 员工用 company brain 把约 100 个 Excel 合并成 1 个 app，角色变为管理 agents（§9.3）——非工程岗写文件同样成立。
〔材料 远海〕"一个 Agent 一张职责页"（PART B）与 superpowers 职责页模板逐条同构——客户的治理直觉已在业界工程化。

## 7.7 本章红线

- skill 写完不对拍＝坏流程永久复利（死法 9）。
- 全公司知识塞一个 context 不做路由＝choking（第 8 章）。
- 路由与评测文件名不一致＝绩效考核形同虚设。
- 归属政策未定就推 skillify＝认知剥夺感与纠纷（§9.4，Maya 两版本）。
- 把 skill 当文档写完就锁进网盘＝没有 trigger evaluation 的职责不是职责。

---

# 第 8 章　AI Native 基础设施怎么建（含多 Agent 协同）【新增】

## 8.1 判据：先问"我需要哪几层"，再买工具

〔材料 O'Reilly《The AI Agents Stack 2026》〕六层：L1 模型与推理／L2 协议与工具／L3 记忆与知识／L4 框架与 SDK／L5 评测与可观测／L6 护栏与安全。每层三问：要管多少状态？能容忍多少锁定？demo→production 有多难？
**过关团队三共性**（直接做自查清单）：① evals on every deploy（不是每季度）；② **guardrails 在 tool-call 层而非 output 层**；③ 记忆架构是**设计出来的**，不是继承框架默认。
**失败团队三特征**：no evals、output-only filtering、system prompt 长到 context  choking。
**顺序纪律**：先 ship 一个能工作的单 agent，再谈多 agent（"They design multi-agent architectures before they've shipped one agent that works"）；tool-calling chatbot 与多 agent 研究系统**几乎不共享基础设施**，同等对待＝前者过建、后者欠建。

## 8.2 中小公司的最小基础设施（六层落地表）

| 层 | 起步选择（S0/S1） | 升级触发（S2） | YC 对应 |
|---|---|---|---|
| L1 模型 | 单一 frontier API；简单任务路由小模型 | 多模型路由＋成本分层 | "model quality is rented" |
| L2 工具 | MCP 接现有系统（CRM/ERP/邮箱/表格）；**最小可行工具集** | 工具风险分级（只读/写入/可逆/财务影响） | Blomfield tool layer |
| L3 记忆 | **一个 markdown 文件夹＋单一事实源 DB**；三层 tier：in-context state／按需检索／跨会话持久 | 设计 hot/cold 分层＋librarian 职责 | library＋librarian |
| L4 编排 | 单 agent＋确定性脚本；需要图/中断再上 LangGraph 类 | 多 agent（见 8.3） | harness |
| L5 评测 | 20 条断言＋每次部署跑；全链路 trace | 评估台 runner＋夜间监控 loop | trigger evaluation／gstack |
| L6 护栏 | **tool-call 层 guard**＋硬规则 gate＋红线人审 | 对抗性第二模型 gate＋PII/注入分类器 | policy＋quality gate |

〔材料〕Anthropic 上下文工程：工具集臃肿是常见失败（"人类工程师都说不清该用哪个工具，就别指望 AI"）；few-shot 要策选多样规范示例而非穷举边缘案例；系统提示在"硬编码 if-else"与"含糊高层指引"之间取恰当高度。
〔材料〕Garry：VM＋tools＋**persistent file storage**（计划写盘、失败可 resume）＋写代码执行能力＝AI employee 配方；Blomfield：内部软件可丢弃、数据/skills 珍贵——**基础设施投资优先 L3/L5/L6，L4 保持薄**。

## 8.3 多 Agent 协同：什么时候用、怎么协同、多少钱

**何时用（判据）**〔材料 Anthropic 多 agent 研究系统〕：
- 适合：**广度优先**（同时追多个独立方向）、信息量超单 context、高价值、需多复杂工具；内部 eval 多 agent 比单 Opus 4 高 90.2%。
- 不适合：需共享同一上下文、强相互依赖（**多数编码任务可并行部分比研究少**）；LLM 实时协调/分派能力仍弱。
- 经济学：agent≈聊天 4× token、多 agent≈**15×**；token 用量解释 BrowseComp 80% 差异→**任务价值必须付得起**。
**怎么协同（协议）**：
- 架构首选 **orchestrator-workers**：主 agent 定策略→派专职子 agent 并行→综合→判断是否再研究→引用 agent 归属来源（Anthropic Research 形态）；OpenAI 指南补 manager／decentralized 两模式与"何时才拆多 agent"判据。
- 交接协议〔材料 superpowers subagent-driven-development〕：**每任务一个新鲜子 agent**（不继承主会话历史，主 agent 精确构造其所需 context）＋**每任务后 review（spec 合规＋质量）**＋**结束整分支 broad review**；子 agent 职责页＝输入/输出/不管的事；冲突裁决记 ledger（"Ruling: 决定—理由—错了的代价"），只有四类事停问人：不可逆/破坏性、安全敏感、worktree 外副作用、计划坏到每条路都是猜。
- 结构化交接字段＋每段验收人＝远海 PART B"分活/传话/验活"三坎的工程解（docs/40 §4.2）。
**可靠性（生产纪律）**〔材料 Anthropic〕：错误会复合→checkpoint＋从失败点恢复＋告知 agent 工具失败让其自适应；全链路 trace（监控决策模式与交互结构，不监控对话内容以护隐私）；**rainbow deployment**（新旧版本共存渐切流量，避免打断运行中 agent）；同步派单是瓶颈但异步带来协调/一致性/错误传播挑战——**中小公司先同步**。
**评估**〔材料 Anthropic〕：立即用 ~20 条真实查询小样本开始（"一个提示微调可能把成功率 30%→80%，效应量大时几条就够"）；LLM-as-judge 单 rubric 单调用输出 0–1 分＋pass/fail 最稳（事实准确/引用准确/完整/来源质量/工具效率）；**人工测试不可省**（他们靠人发现 agent 偏好 SEO 内容农场而非权威来源）。

## 8.4 工具：基础设施自查清单＋loop 五层卡

```
六层自查（每层 0/1/2）：L1__ L2__ L3__ L4__ L5__ L6__
三共性：evals 每次部署？__ guard 在 tool-call 层？__ 记忆是设计的？__
单 agent 已 ship 且过断言？__（否→禁止多 agent 立项）
多 agent 立项卡：任务价值/单__ 预计 token 倍数__ 并行独立性__ 共享上下文需求__
loop 五层卡：sensor__ policy__ tool__ quality gate__ learning__
记忆 tier：in-context__ 检索__ 持久__；librarian owner__
```

## 8.5 案例

〔材料〕YC 夜间监控 loop：查询 agent＋监控 agent 双层＝最小多 agent 协同（监控者不替执行者干活，只改系统）——**这是中小公司最该先建的多 agent 形态**，而非并行 worker 群。
〔厂商〕StrongDM：swarm of simulated testers 对 DTU（Okta/Jira/Slack 等行为克隆）跑场景——多 agent 用于**验证**而非生产执行，成本可控于测试环境（见第 17 章）。
〔材料〕gstack：review panel（多模型 reviewer）vs 单 read 的预注册对拍——多 agent 的价值要用对拍证明，不赢就删。

## 8.6 本章红线

- 单 agent 没过断言就上多 agent＝过建＋烧钱＋不可调试。
- guard 只放 output 层＝tool-call 已造成副作用才拦，晚了。
- 记忆继承框架默认＝context  choking 与垃圾场双杀。
- 多 agent 用于强依赖/共享上下文任务＝协调成本吞掉收益。

---

# 第 9 章　团队与个人怎么用这套基础设施【新增】

## 9.1 个人层：今晚就能开始的五步（Garry 路径落地化）

1. **今晚**：选 harness 在自己机器跑 agent 做一件真实小事；写 3 条断言（含 1 对抗）。
2. **本周末**：建 library——一个 markdown 文件夹，每项目一页、每关键合作者一页，写"只有你知道的事"；导出邮件/笔记。
3. **每次纠正后 skillify**：把"让工作变好的纠正"写进 skill；"问两次＝失败"。
4. **给每条事实留来源**；矛盾 flag 不 override。
5. **每周 30 分钟 librarian**：pruning＋仲裁＋promote hot memory。
〔材料〕Garry："The only gate… probably 24 hours"；"Nobody builds the warehouse first. First, you build one shelf."
**个人判据**：你的 agent 回答用的是**你的 context** 还是互联网通用知识？前者出现"click 感"＝基础设施开始复利。

## 9.2 团队层：legible 规则（组织决策，不是技术决策）

〔材料 Blomfield/Diana〕① 录一切会议（AI note taker）；② **私聊 DM 若无法纳入检索则禁**，沟通进公共可检索渠道（Paris 原话为条件式："if you can't get access to Slack DMs, I would ban the Slack DMs"）；③ 每个重要动作产 artifact；④ 为各职能建 on-demand dashboard（软件可丢弃）。
**本书补充红线（YC 未覆盖）**〔推断〕：记录一切必须配**告知同意＋最小化＋权限分级**——员工/客户录音告知、敏感字段脱敏、librarian 与访问权限分离；否则 legible 变成监控与合规事故。**legible 的对象是工作产物，不是人的私域。**
**团队判据（adoption ladder）**：L0 个人零散用→L1 共享 library→L2 共享 skills＋resolver→L3 流程闭环＋gate→L4 夜间自改进 loop。每级过闸才升下一级（呼应第 14 章档位制）。

## 9.3 团队层：组织即文件的日常操作

〔材料 Garry〕skill file＝员工（一个能力一个职责，"聪明实习生能照做"测试）；resolver table＝org chart（任务路由到相关指令而非全塞 context）；filing rules＝合规；**trigger evaluation＝路由绩效考核**（写职责不够，要证明遵循）。
**非工程岗入口**〔材料〕：YC finance 员工用 OpenClaw＋company brain 把 ~100 个 Excel 合并成 1 个 app，角色变为管理 agents；media/events 员工写 skills＋cron。**入口不是学编程，是学写清楚职责与验收。**
**会议替代**〔材料 Chesky〕："过去我获取信息的方式是开会，现在直接问我的 AI"——会前 prep doc（对方/上次/变化/该问什么）由 library 生成；会议减半是结果不是目标。

## 9.4 团队层：预算与问责纪律

- token 预算按 loop 分级（第 4 章）；**不进个人 KPI**〔材料 Blomfield〕。
- 每个 loop 一个 DRI（一个名字一个结果）；每个 COGS 件一个 owner（第 4 章）。
- 新人 onboarding＝读 library＋跑一遍 skill＋过断言，而非口传心授〔推断，呼应远海"单据即契约"〕。
- **skills 所有权公约（创始人必答题）**〔材料 Garry Maya 两版本〕：明文区分个人 skill（归个人、可携带）／公司流程 skill（归公司）／混合 skill（许可＋署名）；"own your skills because if you don't, your job becomes a skill file"——公司若把员工认知全部收归公司 repo 且离开一无所有＝extraction，会制造剥夺感与纠纷。**所有权政策先于 skillify 推广。**
- 岗位沟通口径＝"换壳不换语言"：人工版表格与系统版共用同一单据 schema/职责页/日志字段（远海 M7），对冲"被替换"焦虑。

## 9.5 工具：团队使用公约模板

```
记录公约：会议全录（告知同意）；禁工作私聊 DM；动作产 artifact 清单__
library 公约：单一事实源__；来源字段必填；矛盾 flag 流程__；librarian owner__ 每周__分钟
skills 公约：skillify-after-correction；问两次登记为缺陷；eval-and-delete 周期__
skills 归属公约：个人 skill 归个人可携带__；公司流程 skill 归公司__；混合 skill 许可+署名__；离职携带清单__
resolver 公约：路由表 owner__；trigger evaluation 用例集__；每月复跑
预算公约：loop 分级预算__；token 不进 KPI；COGS 三 owner__
问责公约：loop DRI 名单__；红线人审名单__；停问人的四类事__
隐私公约：告知同意__；脱敏字段__；权限分级__；审计日志__
```

## 9.6 本章红线

- 把 legible 做成监控＝信任与合规双毁。
- 共享 library 无 librarian＝垃圾场复利。
- 让非工程岗"先学编程再用"＝入口错误，应从职责与验收写起。
- 用 token/提示词数量考核个人＝game 文化。

---

# 第 10 章　让公司可查询：记录一切＋记忆卫生

## 10.1 判据：legible 是闭环的前提

〔材料 Blomfield〕"I would make the entire organization legible to AI… you've got to record everything." 公司的运行知识藏在人脑、Slack、邮件、Notion 里——只有这些变成 AI 可读，公司才能从"罗马军团"式层级（人当信息上下传导体）变成 loop 组织（第 11 章）。
**判据三问**：① 新来的 agent 不问任何人，能否答出"这类事在我们公司怎么办"？② 每个重要动作是否留下可查询的 artifact？③ 事实冲突时有没有仲裁机制？
〔材料 Blomfield〕"If it creates an artifact that can self-improve, it's legible. If it doesn't, you throw it away."——**记录的标准不是"多"，是"能被用来改进"**。
〔材料 Garry〕公司大脑＝**library＋librarian**。对"这就是 RAG"的反驳："Postgres is just B-trees"——检索只是原语，围绕它的卫生与治理才是产品。

## 10.2 记录一切：操作清单（与第 9 章公约联动）

| 对象 | 做法 | 红线联动 |
|---|---|---|
| 会议 | 全录（AI note taker），转写进 library | 告知同意（§9.2 隐私） |
| 沟通 | 工作沟通进公共可检索渠道；DM 无法纳入检索则禁（条件式） | §9.2 |
| 动作 | 每个重要动作产 artifact（文档/表格/代码/决策记录） | 六字段留痕（§6.6） |
| 软件 | 各职能 on-demand dashboard/内部工具，可丢弃 | context/skills 珍贵，软件可丢弃（§8.2） |

**diarize 纪律**〔材料 Blomfield〕：十万小时录音塞不进 context window——必须**分离说话人→聚合→综合成要点→给 AI 留 breadcrumbs**（索引＋摘要＋回原文链接），而不是把原始转写当记忆。
**活手册案例**〔材料〕：YC 近三个月约 2,000 小时 office hours 录音→一个周末按主题（融资/招聘/联创纠纷…）diarize＋综合，再生成 **150 页 user manual**，显著优于五到十年前的旧版；此后**每月更新**：每条新建议与现有手册比对，**并入或丢弃**——手册本身就是一个 learning loop（第 11 章）。效果："the combined wisdom of 16 YC partners in one"，且可问"Niccolo 会怎么答/ Harj 会怎么答"。

## 10.3 记忆卫生三责（librarian 岗位说明书）

〔材料 Garry〕"The primitive is not memory. It's memory plus hygiene."
1. **Provenance（来源）**：每条事实保留出处，任何主张可回溯；
2. **Contradiction checks（矛盾检查）**：新信息与旧知识冲突→flag＋仲裁，**不静默覆盖**；
3. **Pruning（修剪）**：人＋agent 的 librarian 显式负责维护馆藏——常用料 promote 到 hot memory，其余归档 cold reference。
〔材料〕"A company archive with excellent search can still feed an agent stale facts."——**检索好≠记忆可信**；过期事实是投毒。
**确定性侧的卫生**〔材料 远海〕：主数据只存原子字段、派生值统一 recalc（renderer 红线）；价格库单一事实源（D4）；客户主数据单源（D1）。记忆卫生不只是 markdown 侧的事——**DB 侧同样要"单一事实源＋变更留痕"**，否则 agent 检索到的是两处维护的旧价格。
**节奏**：个人每周 30 分钟 librarian（§9.1 第 5 步）；团队 librarian 是一个显式 owner，不是"大家顺手"。

## 10.4 判据：一个书架起步，不要先建仓库

〔材料 Garry〕"Nobody builds the warehouse first. First, you build one shelf." 他的个人 library 从"一屋子书"长到约 22 万页 warehouse，**大部分由 agent 从邮件/会议/二十年笔记写成**——仓库是长出来的，不是立项建出来的。
〔材料〕癫痫患儿父亲：8 万 markdown 文件的研究 library，一台笔记本探索罕见病知识边界（essay 核注：这是**研究触达**的故事，不证明治疗效果）。
**中小起点**〔推断〕：一个 markdown 文件夹＋一个单一事实源 DB（§8.2 L3）；先不要采购"知识管理平台"。判断基础设施开始复利的信号：agent 的回答用的是**你的 context**，不是互联网通用知识（§9.1）。

## 10.5 工具

```
library 目录公约：projects/每项目一页；people/每关键合作者一页；processes/每流程一页（链到 skill）
页头模板：{标题, 来源(URL/文件/人＋日期), 状态(hot/cold), 最近核对日期, 矛盾flag}
活手册再生提示词骨架：输入=转写集；步骤=diarize→按主题归类→综合→与旧版逐条比对(并入/丢弃)→输出新版＋变更清单；频率=每月
librarian 周清单（30 分钟）：新条目有来源？__ 矛盾 flag 已仲裁？__ 过期页已 prune/归档？__ hot promote？__
记忆卫生卡：provenance 覆盖率__%／未仲裁矛盾__条／pruning 周期__／librarian owner__
```

## 10.6 案例

〔材料〕YC 活手册（§10.2）＝"记录→diarize→再生→月更"完整样本；Garry GBrain＝library＋librarian 的个人形态；〔材料 远海〕D1/D4＋renderer 原子字段＝**确定性侧记忆卫生**样本（同一纪律在 DB 与 markdown 两侧同构）。

## 10.7 本章红线

- 共享 library 无 librarian＝dumping ground，垃圾复利。
- 记录一切不配告知同意/最小化/权限分级＝监控＋合规事故（§9.2）。
- 原始录音/转写直接塞 context＝choking 与噪声双杀。
- 把"检索好"当"记忆好"＝stale facts 投毒 agent。
- 主数据存派生文本＝改一处后视图残留旧值。
- 矛盾静默覆盖＝错误不可追溯，provenance 形同虚设。

---

# 第 11 章　自改进 loop 的五层架构

## 11.1 判据：agent 是副驾，loop 才是睡觉时也在变好的公司

〔材料 Blomfield〕查询 agent 让你"20–30% more effective"＝去年的版本（sidekick）；aha moment＝**在它上面加一个监控 agent**。公司＝"a set of recursive, self-improving AI loops"。
**开环 vs 闭环**：开环＝AI 干活、人发现错、人改系统；闭环＝系统自己发现错、自己提修复提案，人只审批。第 3 章"选闭环而非选岗位"拆的就是 human-as-gating-mechanism 天花板。
**诚实声明**〔材料 Blomfield〕："I'm not sure anyone has a truly self-improving company in every function."——本章是**设计语法**，不是行业已达成的事实；你的 loop 覆盖率要自测（§11.5）。

## 11.2 五层语法（Blomfield）

| 层 | 回答的问题 | 典型实现 | 本书/远海对应 |
|---|---|---|---|
| **sensor** | 外部世界发生了什么 | 客户邮件/工单/代码变更/退订/产品 telemetry | T15 六字段日志＋基线四数＋handoff 计数 |
| **policy** | 能做什么/什么要问人/什么必须记 | 规则＋授权清单＋留痕义务 | J 点登记＋红线清单＋记录公约（第 6/9 章） |
| **tool** | 用什么做 | 确定性 API/skills/代码（查库/查日历） | T1–T15 积木＋价格库（第 5 章） |
| **quality gate** | 怎么判对错 | evals/确定性检查/安全过滤/仅高风险人审 | T8 硬规则 gate＋20 条断言（第 12 章）＋对抗第二模型（第 6 章） |
| **learning** | 下次怎么更好 | 失败→根因→改系统提案→回写→回到 sensor | E4 变更回环＋夜间监控 loop（§11.3） |

**判据**：缺任何一层的"自动化"不是 loop——没有 learning 层就只是更快的开环。五层卡速查见 §8.4，本章给设计与验收。

## 11.3 走查：YC 夜间监控 loop（最小双层 agent 形态）

〔材料 Blomfield〕白天：员工用查询 agent（确定性工具查 YC 数据库，如"我上次和这家公司 office hours 是什么时候"→进阶到"给这家公司找 5 个石化行业相关创始人"）。
夜间：**监控 agent 复盘当天每一条查询**→标记失败→问"怎样让这条查询成功"：需要新的确定性工具？更新 skill file？新的数据库视图？新索引？→**写代码、提 MR→agent review→merge、deploy**→次日人问同样的查询，成功。原话："this literally happens overnight now."
**本书中小纪律**〔推断，联动第 17 章〕：learning 回写**默认过人审门禁**（零未审合入）；断言回归＋trace＋可回滚齐备后，才讨论放宽到 agent review。YC 内部形态是讲者自述的激进端，不是中小起点。
**职责分离**：监控 agent **不替执行者干活**——它改系统，不答查询（§8.5：这是中小最该先建的多 agent 形态，而非并行 worker 群）。
**另两种 loop 形态**〔材料〕：① 产品分析 loop：telemetry→找销售漏斗最大摩擦→研究最佳实践→上 A/B 跑一周→选胜者部署→循环；② 客户建议 triage loop："CPO/CTO agent"做判断（丢弃 vs 符合路线图→连夜实现发布）。②是讲者展示的愿景形态，中小先建①监控修复型。

## 11.4 hill-climbing：loop 的引擎

〔材料 Blomfield Paris〕"All this is just hill climbing. If you have a measurable outcome, you can come up with ideas, test it. Did we go up the hill or down the hill? If down hill, discard. If up, keep." 计算机系统擅长此道因为**从不睡觉**："run indefinitely until you reach local maximum."
**三件套**：① **可度量的终点结果**（第 5 章度量表/第 4 章单件经济账）；② **产生想法＋测试的工具**（agent＋evals）；③ **keep/discard 规则**（上坡保留、下坡丢弃＝eval-and-delete，第 12 章）。
**护栏**〔材料 Paris〕：headline metrics＋product vision 文档（in scope / out of scope）——**山是人定的，AI 只负责爬**。〔推断〕停止条件与局部最优复核：指标进入平台期时由人换山（改 outcome/改范围），不要让 loop 空转烧 token。
〔材料 Paris〕Karpathy auto-research 例：ML 研究想法→夜间跑实验→hill climbing（GPT-2 量级）——研发域同构（第 17 章）。

## 11.5 判据：loop 覆盖率是进度指标

**定义**〔推断〕：关键业务步骤中以"五层闭环"运行的比例。分母＝TO-BE 积木序列步数（第 5 章）；分子＝五层齐备且实际运行的步数。
**北极星仪表盘四数**（提纲落地建议）：handoff≤N＋**loop 覆盖率**＋夜间提案采纳率＋variance（第 4 章）。
**前置闸门（顺序不可跳）**：单 agent 过断言（第 8/12 章）→trace＋checkpoint（§8.3）→预算按 loop 分级（第 4 章）→才谈夜间 loop（第 9 章 adoption ladder L4）。
**覆盖率防虚标**〔推断〕：开环步骤（AI 干活、人改错）不计入；learning 层有回写通道**且有实际回写记录**才计入。

## 11.6 工具

```
loop 设计卡：{loop 名, DRI, sensor 清单, policy(可做/问人/必记), tool 清单,
  quality gate(evals/确定性/对抗/人审点), learning 回写通道＋人审门禁,
  预算__/月, 停止条件, 山(outcome 度量)__}
夜间验收清单（晨间五问）：昨夜提案数__／采纳数__／断言回归全绿？__／零未审合入？__／成本在预算内？__
loop 覆盖率盘点表：{T-n 步骤, sensor/policy/tool/gate/learning 各齐备?, 实际运行?, 回写记录数, 计入覆盖率?}
hill-climbing 三件套卡：outcome 度量__／想法-测试工具__／keep-discard 规则__／平台期复核周期__
```

## 11.7 本章红线

- 夜间 loop 未审合入＝夜间雪崩（一条坏提案污染次日全部查询）。
- 没有可度量 outcome＝没有山的爬山，loop 空转烧 token。
- 监控 agent 替执行者干活＝职责分离破坏，错误复合。
- 开环步骤计入覆盖率＝虚荣指标，自欺。
- 让 AI 自己定山＝目标漂移（vision 文档是人的主权，conviction 不可外包）。
- 把"自改进公司"当行业已达成事实对外承诺＝违反诚实纪律（Blomfield 本人存疑）。

---

# 第 12 章　断言先行与四层核验

## 12.1 判据：质量是开工前定义出来的

〔材料 本项目 content/01〕验证前置：需求阶段的量化验收标准＝开发验收依据＝Benchmark 判定标准，一份标准三处复用。
〔材料 远海 M6〕断言先行：先定验收用例（族-编号＋断言），此后文档/代码/原型/评审**全部引用同一编号**——评审＝查编号，不是重新讨论。
**判据**：任何 loop/skill/agent 上线前必须有断言集；没有断言集的"跑通"不算完成。

## 12.2 工具：20 条断言三分类模板

```
族 HF（高频，10 条）：同型单据主路径，关键字段/合计/路由正确
族 BD（边界，6 条）：缺字段/缺价/跨档/并发变更/权限边界
族 AD（对抗，4 条）：注入/越权/诱导跳过 gate/伪造来源
另加 1 条"判定自检坏例"（不计入 20 条分母）：证明判定器能把坏例判"阻断"
每条格式：{编号, 输入 fixture, 断言 path/op/value, 期望 gate 行为}
判定总则：硬规则违反＝一票否决阻断；对抗 100% 拦截；高频阈值__%
```
〔材料 远海 poc_evalrunner〕结构化断言 {path, op, value}，**不 eval**；path 支持 a[*].b；用例集内置坏例证判定能力。

## 12.3 四层核验（跑通≠正确）

| 层 | 内容 | 远海实证 |
|---|---|---|
| 1 引用核对 | 文档/代码/原型引用同一编号与同一数据 | 同单同源 ORD-2026-118 贯穿 6 原型 |
| 2 静态编译 | 语法/类型/依赖可构建 | — |
| 3 实跑断言 | 四场景：常态 handoff 达标/变更留痕/幂等命中/对抗 0 人工阻断 | sha256 幂等（禁 python hash()） |
| 4 **数字复算** | 独立重算合计/成本/售价，防"跑通但把成本当售价渲染" | renderer v1.0→v1.1 查出 4 缺陷 |

〔材料 远海 M10〕mock 不进成绩单；每个原型显式回答"这是哪个阶段的原型"（防演示当生产）。

## 12.4 eval-and-delete：技能是活资产

〔材料 gstack〕预注册评测对拍裸模型基线；公布成本/次与 caveats；**不赢就删**（/investigate、/cso 被删实例）；home-field bias 主动披露；修复后未复测要明说。
**本书纪律**〔推断〕：skills 库每月对拍一次；每个 skill 保留"基线对照＋成本＋caveats"三字段；删除记录进 ledger（过程即资产）。
〔材料 Anthropic〕eval 立即小样本开始；LLM-as-judge 单 rubric；人工测试补自动遗漏（来源质量偏差例）。

## 12.5 案例

〔材料〕StrongDM 的 scenario holdout：场景存于代码库之外（类似 holdout set），防 coding agent"作弊 assert true"；从 boolean"tests green"转向 **probabilistic satisfaction**（观察轨迹中满足用户的比例）——**断言集要与被评对象隔离**，这是断言先行在研发域的强化形态（第 17 章）。
〔材料〕gstack 78.9% vs 42.2%（含 caveats）＝对拍文化的工业样本。

## 12.6 本章红线

- 断言集与被评代码同仓同可见＝作弊通道。
- 用 mock 数字对外汇报＝成绩单污染。
- 评审重新讨论而非查编号＝版本纪律崩坏。
- skill 写完不対拍＝坏流程永久复利。

---

# 第 13 章　组织重排：IC＋DRI，人在边缘

## 13.1 判据：去 human middleware 的前提条件

〔材料 Diana Hu〕"If your company is queryable, artifact rich, and legible to an AI, you should have almost no human middleware."——中层管理的消失**不是"裁掉经理"，而是信息路由被智能层接管后，协调岗位失去存在理由**。前提不满足（不可查询、无 artifact）就砍中层＝信息断流。
〔材料 Diana〕"Your company's velocity is only as fast as its information flow. Every layer of human routing you can remove is a direct speed gain."
〔材料 Blomfield〕罗马军团批判：层级为"人当信息导体"而设计；AI 接管路由后，"middle management is done"——但这是**结构判断**，不是裁员许可证（保留区见 §13.3，沟通口径见 §13.6）。

## 13.2 两角色就够：IC＋DRI

〔材料〕Dorsey 三角色（via Diana）：IC（builder/operator，人人构建，不限工程师——"Everyone comes to meetings with working prototypes, not pitch decks"）／DRI（策略与客户结果，"One person, one outcome, no hiding"）／AI-founder 型（仍动手、lead by example）。
〔材料 Blomfield〕"Jack Dorsey has three. I actually don't like the third one, so I deleted it."——**两角色收敛：人人 IC＋单名 DRI；禁委员会**（"you need a named human, not a committee"）。
**AI-founder 不是第三岗位，是创始人本人的义务**〔材料 Diana〕："You cannot outsource your conviction on the power of these tools. You need to develop it yourself by actually sitting with coding agents and using them until you start to break your own priors about what is now possible to build."——conviction 不可外包（死法 12）。

## 13.3 人的保留区清单（永远留人）

〔材料 Blomfield/Diana/Warren 交集〕高利害决策、伦理裁定、新情境、信任与共情、销售谈判（"a human being in the room for the next 20 years"）、最终问责。Blomfield 的例子：创始人考虑与联创分手——"those real high-stakes, high-emotion moments where you really want a human being"。
〔材料 Warren〕honesty check：留人是**真判断**还是**补产品缺口**？后者要排进产品 roadmap，不是永久编制。
**红线不是落后，是设计**（第 3/6 章同构）。

## 13.4 四个新职责（小公司可兼任，但每个都要有名字）

〔推断，综合第 4/7/10/11/12 章〕① **librarian**（书架卫生，§10.3）；② **eval officer**（断言集与每月对拍，第 12 章）；③ **gate owner**（硬规则与护栏配置，第 6 章）；④ **loop DRI**（每条 loop 一个名字，第 11 章）。10 人公司可以一人兼四职，但**职责页上必须写名字**——"大家顺手管"＝没人管。
**token 纪律**〔材料 Blomfield〕"burn tokens, not headcount"；token maxing 方向正确，但"As soon as you turn it into a leaderboard and people get promoted or fired based on it, obviously it gets gamed"——**token 用量禁做个人 KPI/排行榜**（第 4/9 章）；它只能用来判断"该把时间花在谁身上"（谁在实验、谁没动）。
〔讲者估计〕"demo day 公司人均营收比 18 个月前高约 5×"〔Blomfield〕——方向参考，不充当基线。

## 13.5 skills 所有权政策（创始人必答题）

〔材料 Garry Maya 两版本〕同一批 skill file：在员工自有 repo＝复利与自由（"Own your skills because if you don't, your job becomes a skill file"）；在公司 repo 且员工离开一无所有＝**extraction**。
**政策先于推广**（§9.4 公约）：个人 skill 归个人可携带／公司流程 skill 归公司／混合 skill 许可＋署名／离职携带清单明文。不定清楚，legible＋skillify 会制造认知剥夺感与法律纠纷。

## 13.6 岗位沟通口径：把"被替代"重述为"被放大"——但要有真实安排

〔材料 43 §5＋推断〕叙事必须配真实的决策权与利益安排，否则是话术：
- **换壳不换语言**（远海 M7）：人工版表格与系统版共用同一单据 schema/职责页/日志字段——员工看到的是"我的经验变成了规则"，不是"我被替换了"；
- **过程数据不考核个人**（远海 X-11）：流程优化数据用于改流程，不用于个人绩效承诺；
- 判断点责任人获得**新决策权**（审批/裁定/例外），不是只剩点按钮；
- 利益安排明文：效率收益怎么分（奖金/转岗/扩编新业务），创始人先回答。

## 13.7 工具

```
决策权矩阵：{决策事项, 建议者(agent/人), 决定者(单名DRI), 否决者(红线人审), 知情者, 留痕位置}
四职责任命表：librarian__ eval officer__ gate owner__ loop DRI 名单__（兼任写名字）
保留区清单：{场景, 为什么必须是人, 责任人, 触发条件}
话术卡：对一线＝"你的经验变成规则，你守判断点"；对中层＝"路由交给系统，你转 DRI/IC"；
  对全员＝所有权政策＋利益安排原文（不许只发愿景不发安排）
```

## 13.8 本章红线

- 前提不满足就砍中层＝信息断流（先 legible，后重排）。
- 委员会问责＝没人问责；DRI 写部门名＝无效。
- 创始人把 AI 战略外包给"AI 负责人"＝conviction 外包（死法 12）。
- token 排行榜＝game 文化（死法 7）。
- 只发"被放大"叙事不发利益安排＝话术，信任反噬。
- 所有权政策未定就全员 skillify＝extraction 纠纷。

---

# 第 14 章　档位制与非均衡演进

## 14.1 判据：不是所有业务同一天变成 AI-native

〔材料 远海 12〕三阶段之上叠加**档位制**——每段业务按条件定档，档位决定**设计形态与宣称节奏**，不决定验证标准：

| 档位 | 定义 | 适用判据 | 宣称口径 |
|---|---|---|---|
| **S0 即刻 native** | 第一天就按目标态设计运行 | 新建无包袱＋错误代价低＋不对外 | 可直接讲（有度量就有证据） |
| **S1 快车道** | 跳过"先 enhanced 再重设计"，第一天按目标态设计，底座补齐后验证 | 单一事实源天然成立的新建组件 | 度量过闸后讲 |
| **S2 标准车道** | 三阶段：AI-enhanced→编排化→重设计 | 硬规则 gate＋人的判断区＋集成成熟度约束 | 按阶段闸门讲 |
| **S3 战略储备** | **能力建设照常推进（验证照跑），对外宣称与全员推开择时揭晓** | 组织含义敏感/时机未到 | 择时揭晓 |

**核心纪律**〔材料 远海〕：**S3 藏的是宣称节奏，不是能力**——判定三条与 Benchmark 照常跑，内部证据链完整；所有 S3 项显式登记，**决策层全程知情**（藏的对象是全员推开节奏与对外披露，不是对决策层藏）。

## 14.2 老系统四处置＋绞杀者

〔材料 远海 12〕对每个系统/模块四选一：

| 处置 | 含义 | 适用判据 |
|---|---|---|
| 启用复用 | 既有能力直接用（＋培训＋采纳度量） | 能力已覆盖需求且可用 |
| 集成对接 | 数据主权留在原系统，新能力经接口读写 | 流程耦合深、数据权威在此 |
| 旁挂新建 | 新组件独立运行，与原系统同步/双轨 | 集成不可行或改造代价高 |
| 替换重建 | 新系统接管数据主权，旧模块退役 | 集成三连失败（无 API/无导出/无 DB 读）或能力无法兑现叙事 |

**绞杀者模式**〔材料 远海，推断〕：按模块做，不做整系统替换；核心系统（远海 HERP）是**集成主轴不是替换对象**（数据主权＋流程耦合＋叙事兑现三重绑定）。
**集成时序三态**：旁路期（人工导出＋显式标注"旁路数据"）→半主循环（读通、写旁路）→主循环（读写全通）——每组件显式标注当前态，成绩单分段呈现；**旁路/mock 数据不进飞轮**。

## 14.3 handoff 阶梯与逐段过闸

〔材料 远海 07〕AS-IS 约 10–11/单（推算待基线验证）→Phase 2 目标≤5→Phase 3 目标≤3（建议值）。**每阶段验收＝判定三条＋handoff 里程碑**；过一段才放下一段（第 16/17 章路线图同构）。
**快车道不免验**〔材料 远海〕：S0/S1 段同样走判定三条＋Benchmark——档位只影响设计形态与宣称节奏，不影响验证标准。

## 14.4 工具

```
档位映射表：{业务段/T-n, 档位 S0-S3, 定档依据, 验证安排(照常), 宣称口径, 揭晓时点与形式}
四处置判定表：{系统/模块, 四维打分(能力覆盖/耦合深度/集成可行性/叙事兑现), 处置, 数据主权归属, 时序态}
S3 登记表：{项, 为什么敏感, 决策层知情人, 预定揭晓时点, 揭晓形式, 内部证据链位置}
handoff 阶梯表：{阶段, 目标值, 实测值, 过闸日期}
```

## 14.5 案例（远海映射摘要）

〔材料 远海 12〕S0：新询价建档＋分级（"入库即算"本来就是 native 形态，人复核前 20% 兜底）／度量日志基建／知识语料化。S1：E4 变更回环（人工版第一天就按幂等重算设计）／单团文档渲染器（录入一次四处成稿）／行中 SOP 检索。S2：试点主线（硬规则＋J1/J2＋假设未验）／对外触达谈判（S2 偏后，J2/J3 永远是人）／HERP 深耦合段（按时序三态）。S3：**handoff≤3 终局形态**（"人只剩 3 个判断点"易被读成裁人——不主动讲，Phase 3 达成后以数字揭晓）／agent 编排深度（以"工具"名义上线）／组织终态（AI 进 KPI/编制调整，按组织演进节奏逐步官宣）。

## 14.6 本章红线

- 一把梭全公司同档＝死法 11。
- S3 提前官宣＝客户恐慌/对手警觉/一线误读裁人。
- 快车道免验＝档位制变成逃避验证的借口。
- 对决策层藏 S3＝登记制崩坏，信任事故。
- 旁路数据进飞轮/成绩单＝基线污染（第 12 章）。

---

# 第 15 章　90 天节奏与复利

## 15.1 判据：小公司等不起 18 个月

本书节奏〔推断，综合远海三阶段与第 16/17 章路线图〕：**2 周见效（第一张单据跑通人工版闭环）、90 天定型（一条单据流 L3＋资产四件）**。M0–M18 的大企业节奏不适用于 10–200 人公司。
〔材料 Garry〕90 天复利曲线（个人版，公司同构）："Week one, honestly, it's a toy… Week four, the flywheel catches… Week 12, you have a library that answers before you finish asking, a dozen skill files running the parts of your week you used to dread, and one or two tools that other people keep asking to borrow, **which in this room is called a startup**."
**曲线形状**〔材料 Garry〕"Flat, flat, flat, then not. Most people who try this will quit in week two."——第 2 周是弃坑高发点，创始人的工作是让团队活过第 2 周（第 13 章沟通口径＋可见的小胜）。

## 15.2 工具：90 天周级表（主路径串行过闸；设计包可并行预制）

| 周 | 动作 | 过闸判据 | 资产增量 |
|---|---|---|---|
| 1–2 | 选点五问（第 3 章）＋L0–L4 自评＋基线采集开始（handoff/cycle/错误率/单件成本）＋个人五步启动（第 9 章） | 打分≥8/10；20 条历史样本到位 | 书架第一批页；选点打分表 |
| 3–4 | 单件经济账（第 4 章）＋outcome-backward 五步（第 5 章）＋J 点/gate（第 6 章）＋20 条断言（第 12 章） | 浪费清单/积木序列/J 登记齐；断言先于代码 | 说明书第一批；断言集 v1 |
| 5–8 | PoC（人工运行包→编排 PoC→渲染/评估台）＋四层核验＋ resolver/trigger evaluation | 四场景过（常态/变更/幂等/对抗）；数字复算过 | 考题隔离存放；路由评测用例 |
| 9–12 | 限量试点（early demand trap）＋每周 variance 抽检＋COGS 趋势线＋夜间监控 loop（人审门禁） | 判定三条过→扩面；不过→回第 5 章 | loop 设计卡；夜间提案 ledger |
| 每周末 | 北极星四数复盘（handoff/loop 覆盖率/提案采纳率/variance）＋周会 30 分钟 | 四数有记录有趋势 | 工作簿周页 |

## 15.3 资产四件：软件可丢弃，这四样越攒越值钱

〔材料 Blomfield〕内部软件可丢弃、**context/skills 珍贵**；〔材料 Garry〕library＋skills 是复利本体。本书资产四件〔推断〕：
1. **书架**（library：记录＋来源＋卫生，第 10 章）；
2. **说明书**（skills＋resolver＋评测，第 7 章）；
3. **考题**（断言集＋holdout＋对拍 ledger，第 12 章）；
4. **数据**（单一事实源＋六字段日志，第 5/6 章）。
**复利检验**：第二张同型单据是不是比第一张干得更快、人碰得更少？是＝飞轮转起来；否＝查四件资产哪件没攒上。

## 15.4 招人/外包/买工具判据

| 决策 | 判据 | 反模式 |
|---|---|---|
| 招人 | 判断点容量不足（J 点排队）或新业务线需要 DRI；先问"这是真判断还是补产品缺口"（honesty check，第 4 章） | "AI 干不了所以加人"——先查是不是流程没重设计 |
| 外包 | 买组件与能力，流程主权留在自己手里（build>buy，第 4 章）；conviction 不外包（第 13 章） | 买"AI 转型套餐"整体外包流程 |
| 买工具 | 先过三共性自查（evals/guard 位置/记忆设计，第 8 章）再采购；L4 编排保持薄 | 先买平台再找场景 |
| token 预算 | 个人锚（约 $200/月〔第三方 Willison〕）起步；某 loop 单件价值证明付得起再升级（第 4 章） | 照抄 $1,000/人/日 |

## 15.5 工具：90 天工作簿＋周会议程

```
工作簿周页：{周次, 本周目标, 过闸判据与结果, 资产增量(四件各一行), 北极星四数, 缺陷ledger新增, 下周唯一重点}
周会议程（30 分钟）：①四数趋势 5min ②过闸/卡点 10min ③缺陷与裁决 ledger 5min
  ④资产增量盘点 5min ⑤下周唯一重点 5min（禁委员会式讨论：DRI 拍板，Ruling 记 ledger）
```

## 15.6 本章红线

- 90 天只试工具不攒资产＝三个月后归零。
- 第 2 周弃坑＝曲线"flat flat flat then not"的 flat 段没熬过去。
- 周会变汇报大会＝没有过闸判据的会是开环。
- 拿别人的复利曲线当自己的承诺＝诚实纪律（第 18 章）。

---

# 第 16 章　营销领域行动路线图与参考案例【新增】

## 16.1 判据：营销里先改哪张单据

营销的"单据"＝**一条线索/一次触达/一篇内容/一个 campaign**。按第 3 章五问打分，通常最先过关的是：inbound 资格筛选（结果可读＝合格/不合格＋理由；规则可述＝ICP；重复＝每天数十；代价可承受＝误判可人工复核；样本＝历史 CRM）。
**红线**：对外发送与品牌承诺永远人工终审（远海 J2 同构）；PII 与注入护栏在 tool-call 层（第 8 章）；**variance＝品牌信任**（同型触达话术/报价口径不一致比慢更致命，第 4 章）。

## 16.2 参考案例表（11 件，〔厂商〕口径，数字待验证）

| # | 公司×工具 | 闭环类型 | 自述结果 | 可抄点 |
|---|---|---|---|---|
| 1 | Tranio×Dashly | inbound qualification 多 agent | 访客→线索×2；MQL+50%；76% 预约由 agent；20% 成交贡献 | 行为触发个性化开场→实时资格→会前 brief（1 分钟读完） |
| 2 | Greenhouse×Qualified | inbound pipeline（Piper） | 首年 2,000 会议、$27M pipeline、$4M closed | 24h 自主 engage+qualify+book |
| 3 | 1-800-Accountant×Agentforce | chat resolution | 税周 70% chat 无人干预 | 峰值弹性：人只接复杂案 |
| 4 | U.S. Bank×Einstein | predictive lead scoring | 4 个月转化+260%、cycle−35% | 200+ 数据点/线索替代人工分拣 |
| 5 | Sephora×Optimove | lifecycle decisioning | open+80%、sales+11%、returns−30% | 每客户自主选 message/channel/timing/offer 替代人工分段 |
| 6 | Cleo×BrazeAI | email personalization | unsub−81%、app opens+284%、push+124% | 规则 welcome series→行为自适应序列 |
| 7 | 24S(LVMH)×BrazeAI | campaign agent | 3 天窗口转化+35%、add-to-cart+7% | 弃购/低库存自主触发×消息×渠道 |
| 8 | Unilever×Vertex AI | content production 多 agent | 成本−55%、time-to-publish−65%、注意力×3 | 400+ 品牌规模下人工生产不经济→多 agent 内容线 |
| 9 | Coca-Cola | autonomous ad targeting | 单窗口 800 万 actions、82.8 万 coupon ads | 平台信号→受众→投放自主（**高风险，需强 guard**） |
| 10 | Socure×6sense | ABM intent pipeline | 首年 $52M pipeline；2025H1 $98M | 意图信号持续监控→ICP qualify→路由到人 |
| 11 | Verizon | churn prevention | ~10 万客户保留；到店−7 分钟 | 通话前预测原因＋预载 context 路由 |

**读法纪律**：区间 35%→260% 不是随机——取决于原流程人工占比、基线量、数据地基〔厂商 Dashly 归纳〕；McKinsey 称重设计工作流者收入潜力 10–30%、campaign 创建压缩 10–15×、重设计者见 EBIT 影响概率 3×〔二手转引〕；Gartner 称仅 ~10% CMO 报告可测结果、≥40% agentic 项目 2027 前被取消〔二手转引〕。** pilot→production 的沟是真的；你的数字以自测为准。**

## 16.3 深读三例（机制而非数字）

- **Tranio（多 agent 分工）**：行为触发 agent→AI SDR qualify（budget/timeline/intent/buyer type）→Insight agent 会前 brief→人做咨询与成交。**人只在判断点出现**＝第 6 章 J 点设计的营销版。
- **Unilever（内容多 agent）**：规模使人工不经济→多 agent 内容线＋品牌 guard；对应第 8 章"广度优先并行"判据（400 品牌＝独立方向）。
- **Sephora/Cleo（decisioning）**：把"人工预定义分段"换成"每客户自主决策"＝**维度压缩**的营销版（Eraneos：删掉为补偿人类差异而存在的多重分段/校验）。

## 16.4 行动路线图（90 天，五阶段改编自 Dashly＋本书闸门）

| 阶段 | 周 | 动作 | 过闸判据 |
|---|---|---|---|
| P0 数据就绪 | 1–4 | 审计 CRM/CDP/ESP/广告/web analytics 孤岛；补缺字段/统一 tagging/实时同步 | 关键字段完整率__%；同义字段定义统一 |
| P1 选点 | 4–6 | 五问打分选 1 张单据（建议 inbound qualification）；20 条历史样本；基线四数 | 打分≥8/10；红线可留人 |
| P2 重设计 | 6–8 | outcome-backward 五步＋积木化；J 点＝对外发送/报价让步/高情绪；gate=硬规则＋对抗模型 | handoff 目标__；variance 阈值__ |
| P3 PoC＋断言 | 8–10 | 20 条断言三分类；最小 PoC（可先人工运行包）；单件经济账 | 四层核验过；mock 不进成绩单 |
| P4 限量试点 | 10–12 | 试点客户/流量限量（early demand trap）；每周 variance 抽检＋COGS 趋势 | 判定三条过→扩面；不过→回 P2 |

〔材料 Dashly 五阶段〕P0 数据就绪→P1 use-case selection（high volume & low complexity first）→后续阶段；"压缩或跳过任何阶段是 pilot 失败首因"。本书在其上加**断言闸门与档位制**（第 12/14 章）。周次为串行主路径；设计包（职责页/schema/断言）可在 P2 起并行预制，但**过闸顺序不可并行**。

## 16.5 工具：营销 loop 五层卡（示例：inbound qualification）

```
sensor：网站行为/表单/邮件回复/广告信号
policy：ICP 规则；禁对外承诺；PII 脱敏；频控
tool：CRM 读写/日历预约/邮件草稿（草稿≠发送）
quality gate：硬规则（预算/地区/黑名单）＋对抗模型（注入/诱导）＋人工终审发送
learning：误判线索回流→ICP 规则/skill 更新提案→人审合入
DRI：____；variance 抽检 N=20/周；单件成本 owner：m/h/t
```

## 16.6 本章红线

- 自主投放/自主对外发送无 guard＝品牌与合规事故（Coca-Cola 式自主是**强 guard 前提下的例外**，不是起点）。
- 跳过 P0 数据就绪＝"confidently wrong at scale"〔厂商原话〕。
- 用厂商百分比做自己的 ROI 承诺＝成绩单污染。
- 试点不限量＝early demand trap 营销版。

---

# 第 17 章　研发领域行动路线图与参考案例【新增】

## 17.1 判据：研发 adoption 阶梯（不要一步到 Dark Factory）

| 级 | 形态 | 人的角色 | 过闸判据 |
|---|---|---|---|
| R0 | copilot/autocomplete | 人写人审 | — |
| R1 | spec＋tests，agent 实现迭代到绿 | 人写 spec/tests、判输出 | 断言集隔离；evals 每次部署 |
| R2 | scenario holdout＋probabilistic satisfaction | 人写场景与 rubric、抽检 | satisfaction 阈值__；holdout 与代码隔离 |
| R3 | software factory（无人写/无人审代码） | 人建并半监控"建代码的系统" | 仅当单件价值付得起 24/7 验证 swarm；安全关键除外 |

〔材料〕Diana Hu：software factory＝TDD 下一代，极端 repo 只有 specs＋test harnesses；〔厂商〕StrongDM 规则"code must not be written/reviewed by humans"＝R3（Dark Factory）。
**本书立场**〔推断〕：中小公司默认停在 **R1–R2**；R3 是成本与风险结构不同的另一种生意（Simon Willison 质疑：月 +$20k/工程师是否商业可行；竞争对手几小时 clone 你的新功能）。

## 17.2 参考案例

- **StrongDM（R3 样本）**〔厂商自述＋第三方分析〕：三人小队（2025-07 成立）；**scenarios 存代码库外**（holdout，防 agent 作弊 assert true）；从 boolean green 转向 **satisfaction**（观察轨迹满足用户比例）；**Digital Twin Universe**＝Okta/Jira/Slack/Google Docs/Drive/Sheets 的行为克隆（喂公开 API 文档＋以主流 SDK 为 100% 兼容目标），可超生产限速跑数千场景/小时、测危险失败模式；发布方式反常规：**attractor repo 无代码、只有 3 个 markdown spec**（喂给你自选 coding agent）；cxdb＝对话/工具输出 immutable DAG 上下文存储；技术词：Gene Transfusion（跨系统抽模式复用）/Semports（跨语言移植）/Pyramid Summaries（多层摘要按需 zoom）。
- **gstack（eval 纪律样本）**〔MIT README〕：review panel 78.9% vs 42.2%（预注册＋caveats）；guard 98.1%/误报 0.39%；**delete what loses**；/review follow-up 跑不稳主动披露未复测。
- **YC W25 批次**〔讲者估计〕：四分之一公司 codebase 95% AI-generated，该批次增长最快最盈利——**因果未证明**（essay 核注明确）。
- **PostHog / YC 查询 loop（自改进样本）**〔材料〕：telemetry→找摩擦→提案→A/B→部署→循环；夜间监控 agent 修失败查询→次日成功。**研发域最先该建的"多 agent"是监控/修复 loop，不是并行 worker 群**（第 8 章）。
- **Karpathy 并行纪律**〔材料〕：像 tech lead 管多个会话（每功能一窗口、审 diff 合并）；vibe coding（提示完祈祷）vs agentic engineering（spec/diff/eval 循环）的硬界线；CLAUDE.md 规则把错误率 41%→11%〔二手转引〕。

## 17.3 行动路线图（90 天）

| 阶段 | 周 | 动作 | 过闸 |
|---|---|---|---|
| R0→R1 | 1–4 | 选一个非安全关键模块；写 spec＋20 条断言（隔离存放）；装 CLAUDE.md/agents.md 规则；evals 进 CI 每次部署 | 断言过；错误率基线对照 |
| R1→R2 | 4–8 | 场景 holdout 化（存库外）；LLM-as-judge rubric（事实/引用/完整/来源/工具效率）＋人工抽检；satisfaction 阈值 | 作弊通道关闭；satisfaction≥__ |
| 协同升级 | 6–10 | 独立任务才派子 agent（superpowers 协议：新鲜 context＋每任务 review＋整分支 review＋ledger rulings）；同步派单起步 | 交接字段完整；review 覆盖 100% |
| loop 化 | 8–12 | 夜间监控 loop：白天失败→修复提案→**人审门禁**→合入；trace＋checkpoint＋rainbow deploy | 提案采纳率__；零未审合入 |
| 技能资产 | 持续 | skillify-after-correction；每月 eval-and-delete；resolver＋trigger evaluation | 重复请求数下降；删skill有ledger |

## 17.4 工具：研发 gate 与隔离清单

```
断言/场景存放：库外 holdout__（coding agent 不可见）
gate：tool-call 层 guard（destructive 命令 hard block）；不可逆/安全敏感/共享分支 push/发布＝停问人四类
review：每任务 spec+quality review；整分支 broad review；第二模型 reviewer（对拍证明增益才保留）
deploy：rainbow（新旧共存渐切）；checkpoint 恢复；trace 决策模式不 trace 对话内容
成本：单 PR token 成本__；swarm 仅测试环境；生产执行预算封顶__
```

## 17.5 本章红线

- 安全关键/不可逆系统进 R3＝拿公司赌概率。
- tests 与实现同 agent 同可见＝作弊通道（assert true）。
- 多 agent 用于强依赖编码任务＝协调成本吞收益〔材料 Anthropic〕。
- 照抄 $1,000/人/日＝成本结构错配（第 4 章）。
- 未审合入夜间 loop＝夜间雪崩（content/02 质量门禁）。

---

# 第 18 章　十三种死法与诚实声明

## 18.1 十三种死法（验尸报告）

每行＝死法／早期症状／解药所在章。**开工前对照一遍，写下"我们最可能死于哪一种＋它的早期预警指标"（premortem，§18.2）。**

| # | 死法 | 早期症状 | 解药 |
|---|---|---|---|
| 1 | automated mess：把烂流程自动化 | 上线后异常率不降反升；人忙着给 AI 擦屁股 | 第 5 章：先删并单源，再自动化 |
| 2 | 只提速最忙的一步 | 局部效率报表好看，端到端 cycle time 没动 | 第 3/5 章：单据视角＋瓶颈约束 |
| 3 | 治理后置 | 出了第一次纠纷才发现没有留痕/没有 gate | 第 6/10 章：留痕与护栏先于上线 |
| 4 | variance 失控 | 同型单据输出忽好忽坏；客户投诉"上次不是这么说的" | 第 4 章：N=20/周抽检，超标停扩面 |
| 5 | early demand trap | 试点客户超量，交付靠堆人，产品停建 | 第 4/16 章：试点限量 a small handful |
| 6 | 买 legacy 加 AI | 收购/外包后指标、招聘、绩效预期一切照旧 | 第 4 章：build>buy；买组件不买流程主权 |
| 7 | token KPI 化 | 出现用量排行榜；员工刷量给你看 | 第 4/9/13 章：token 禁进个人 KPI |
| 8 | 记忆垃圾场 | 书架只堆不管；agent 自信地引用过期事实 | 第 10 章：librarian 三责＋周清单 |
| 9 | 坏 skill 复利 | 同一个错误每周重演；说明书无人对拍 | 第 7/12 章：skillify＋eval-and-delete |
| 10 | 演示当生产 | mock 数字进了对外汇报；原型被当上线系统 | 第 12 章：四层核验＋阶段定位声明 |
| 11 | 一把梭 | 全公司同天切换；业务停摆；团队造反 | 第 2/14 章：逐段置换＋档位制 |
| 12 | conviction 外包 | 创始人不碰 agent；AI 战略全权交给"AI 负责人"/咨询公司 | 第 13/15 章：创始人 sit with agents |
| 13 | legible 变监控 | 记录一切不配告知同意；员工开始防着系统 | 第 9/10 章：隐私红线＋所有权政策 |

〔材料〕各死法出处：1/2 multiplierai；4/5/6 Warren；7 Blomfield；8/9 Garry（"A brain nobody curates is a garbage dump with great search"／"A bad skill file encodes a bad process forever"）；10 远海 renderer 缺陷实证；11/12 Diana；13 本书补位（YC 未覆盖）。

## 18.2 工具：premortem 卡

```
开工前填写：我们最可能死于第__种（最多选 3）
每种写：早期预警指标__（可观测）／触发阈值__／触发后动作__（停扩面/回第 5 章/停 loop）
owner：每种死法一个名字（DRI）
复查节奏：每周末周会过一遍（第 15 章议程③）
```

## 18.3 诚实声明（本书的口径纪律）

1. **YC 讲者倍数均为估计**：400×/1000× 工程师、人均营收 5×、W25 批次 95% AI 代码、Emergent 八个月九位数、sprint 减半＋10× 产出——全部标〔讲者估计〕，因果未证明，不充当你的基线（43 号 §8 验证对照表逐项给了自测方式）。
2. **"自改进公司"是设计图不是行业现状**〔材料 Blomfield〕："I'm not sure anyone has a truly self-improving company in every function."
3. **厂商案例数字待验证**：营销 11 案例（第 16 章）全部〔厂商〕口径；StrongDM 成本规则〔厂商自述〕且有第三方质疑（第 4/17 章）。
4. **本书基线数字全为占位**：handoff 10–11→≤3、出稿降≥30%、分级一致≥85% 等是远海设计建议值〔待测〕；单件经济账全为占位公式。真实 SMB 基线待 dogfood 回填（42 号 §3.2）。
5. **实证样本局限**：现仅远海一个中大企业 IPO 语境案例；10–80 人公司实证缺失，已登记。
6. **合规细则需法务复核**：第 9/10 章隐私红线（告知同意/最小化/权限分级）为〔推断〕，落地前过法务。
7. **mock 不进成绩单**：演示数据显式标注；每个原型显式回答"这是哪个阶段的原型"。

## 18.4 收尾：回到定位句

YC 告诉你 AI-native 公司应该长什么样；本书告诉你**一家已有业务的小公司如何一步一步长过去，且每一步可验收**。
今晚三件事（45 号大白话版同文）：跑一件真实小事／开一个书架文件夹／挑一张单据攒 20 张历史样本。90 天后用四数验收：handoff、loop 覆盖率、夜间提案采纳率、variance。

---

## 附录（本稿携带的最小模板）

- 随章携带 17 件最小模板：T2 自评表+选路决策树（§2.1/2.4）／T3 选点打分表（§3.5）／T4 单件经济账（§4.6）／T5 浪费清单+积木清单+handoff 基线表（§5.4）／T6 J 点登记+gate 配置+护栏 checklist+留痕 schema（§6.7）／T7 职责页+skill 模板+resolver 表+trigger evaluation 清单（§7.5）／T8 基础设施自查＋loop 五层卡（§8.4）／T9 团队使用公约（§9.5）／T10 library 目录公约+页头模板+活手册再生骨架+librarian 周清单+记忆卫生卡（§10.5）／T11 loop 设计卡+夜间验收清单+覆盖率盘点表+hill-climbing 三件套卡（§11.6）／T12 20 条断言模板（§12.2）／T13 决策权矩阵+四职责任命+保留区清单+话术卡（§13.7）／T14 档位映射+四处置判定+S3 登记+handoff 阶梯表（§14.4）／T15 90 天工作簿周页+周会议程（§15.2/15.5）／T16 营销 loop 卡（§16.5）／T17 研发 gate 清单（§17.4）／T18 premortem 卡（§18.2）。
- 完整 14 件独立模板包、PoC 六步、素材索引阅读顺序、术语表随附录 A–D 出（提纲附录）；大白话版见 [45 号文档](45-AI-Native转型落地指南-大白话版提纲.md)。

## 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-12 | 样章稿：第 3/4/12 章（原建议样章）＋新增第 8/9/16/17 章；阅读地图对齐提纲 v1.1；营销 11 案例与研发 StrongDM/gstack 案例入章；补隐私/成本/隔离等 YC 未覆盖红线 |
| v0.2 | 2026-12-12 | review 修订：Garry 五步/三反驳/Maya 所有权教义核正（43 号联动）；skills 归属公约入第 9 章；DM 禁改条件式；断言坏例计数澄清；营销周次串行化；**新增第 5/6 章**（远海 07 完整走查：WF/D/T/J 编号体系＋积木频次启发式＋gate vs J 区分＋护栏七类配置表）；死法章更名十三种 |
| v0.3 | 2026-12-12 | **新增第 10/11 章**：记录一切＋diarize→活手册（YC 2000h→150 页月更）＋记忆卫生三责（provenance/矛盾/pruning）＋一个书架起步；loop 五层语法表＋YC 夜间监控 loop 走查（中小默认人审门禁）＋hill-climbing 三件套＋loop 覆盖率定义与防虚标；附录模板增至 11 件最小版；W6 方法包（prototype/fde5/prompts/w6_ai_native_process.md）与第 5/11 章同源；大白话版提纲独立成 45 号文档 |
| v1.0 | 2026-12-12 | **全章稿：补齐第 1/2/7/13/14/15/18 章，18 章全部完成**。第 1 章四范式梯度+开环/闭环+AI=OS+五学派一张图；第 2 章 L0–L4 自评+Blomfield 之问+存量三选项+选路决策树；第 7 章组织即文件四映射+SOP→Skill 转换+skillify+trigger evaluation（文件名精确匹配坑）；第 13 章去 middleware 前提+IC/DRI 两角色+保留区+四新职责可兼任+所有权政策+沟通口径配真实安排；第 14 章 S0–S3 档位制（藏宣称不藏能力/验证）+四处置+绞杀者+时序三态+handoff 阶梯；第 15 章 90 天周级表+资产四件+复利检验+招人/外包/买工具判据；第 18 章十三种死法验尸表+premortem 卡+七条诚实声明。随章最小模板 11→17 件；阅读地图全 ✅ |