# YC AI-Native 公司方法论综述

> 文档版本：v1.2 | 日期：2026-12-12 | 类型：一手素材综述（详细版）
> 读者：**公司创始人、新业务操盘手**（含存量中小企业转型负责人）
> 素材：`reference/yc-ai-native/` 7 件一手（4 篇 YC 官方 transcript＋1 篇自动字幕＋1 篇 ai.engineer 官方 essay＋gstack MIT README）；**7 件均已配中文译本（`reference/yc-ai-native/zh-cn/`，2026-12-12，AI 翻译＋抽查核验——〔材料〕引用仍以英文原文为准）**；交叉素材 `reference/ai-native/`、`reference/domain-roadmaps/`
> 口径纪律：本文所有倍数/营收/百分比均标注来源性质——〔官方 transcript〕〔讲者个人估计〕〔厂商自述〕〔第三方分析〕。**讲者估计不等于可复算基线**，采纳前请自测。
> 配套：[42-指南提纲](42-AI-Native转型落地指南提纲.md)｜[44-指南 v1.0 全章稿](44-AI-Native转型落地指南.md)｜[45-大白话版提纲](45-AI-Native转型落地指南-大白话版提纲.md)｜[yc-ai-native/README](../reference/yc-ai-native/README.md)

---

## 0. 三十秒版本

YC 在 2026 年把"AI-native 公司"从口号变成了一套可操作的 org design：

1. **公司不是"用 AI 的组织"，而是一组递归自改进的闭环**（sensor→policy→tool→quality gate→learning），加一个**公司大脑**（全部记录＋策展记忆），加**边缘上的人**（高利害判断、信任、销售）。
2. **层级制的前提已失效**：中层管理的存在理由是"人脑只持 7 件事、信息要靠人路由"。把公司变得对 AI 可读（legible/queryable），路由就交给智能层。
3. **资产观颠倒**：数据、上下文、skills 是珍贵资产；内部软件是一次性耗材，模型变强就扔掉再生成。
4. **组织即文件**：skill file＝有职责的员工，resolver table＝组织架构图，filing rules＝流程合规，**路由本身要被评测**。
5. **经济命题**：burn tokens, not headcount；但 token 用量只能做方向信号，不能做 KPI。服务公司另有生死线：**variance（输出不一致）比慢和贵更致命**。
6. **学习纪律**：纠正完工作后把纠正过程 skillify；"同一件事问两次＝第一次学习没被捕获"。
7. **诚实边界**：Blomfield 在 Paris talk 开场即声明"no one knows how to do this… this is very theoretical"〔自动字幕原话，常被误引为 "largely theoretical"〕；batch talk 中亦自留余地"I'm not sure anyone has a truly self-improving company in every function"；YC 明确这套打法面向**新建公司**，存量公司怎么迁是它不覆盖的空位（也是本系列指南的补位）。

---

## 1. 背景与人物：为什么是 YC、为什么是 2026

### 1.1 时间线（素材内可核）

| 时间 | 事件 | 出处 |
|---|---|---|
| 2024-10 | Claude 3.5 第二修订版后，长程 agentic coding 开始"复合正确性而非错误"（StrongDM 团队观察） | 〔第三方分析引 StrongDM〕simonwillison.net 2026-02-07 |
| 2025-07 | StrongDM AI 三人小队成立，规则"no hand-coded software" | 同上 |
| 2025-11 | Opus 4.5 / GPT 5.2 拐点：coding agent 可靠跟随指令承担复杂任务 | 〔第三方分析〕Simon Willison |
| 2026-02 | StrongDM 公开 Software Factory / Dark Factory 描述 | 同上 |
| 2026-04-24 | Diana Hu《How To Build A Company With AI From The Ground Up》 | 〔官方 transcript〕YC Library OX |
| 2026-05 | Blomfield batch talk《How to Build a Self-Improving Company with AI》 | 〔官方 transcript〕YC Library Qf |
| 2026-06-03 | Charlie Warren《How to Build an AI-Native Services Company》 | 〔官方 transcript〕YC Library Rk |
| 2026-07-17 | Garry Tan《Every company should have a Brain》（AI Engineer World's Fair） | 〔官方 essay〕ai.engineer |
| 2026-08-06 | Garry Tan《Own Your Intelligence》（Startup School 2026） | 〔官方 transcript〕YC Library WX |
| 2026-08-14 | Blomfield《Building And Structuring An AI Native Company》（Startup School Paris） | 〔自动字幕〕YouTube Z3JyAqh4ixg |
| 2026-11 | gstack 预注册评测：review panel / destructive guard / "delete what loses" | 〔MIT README〕garrytan/gstack |

### 1.2 人物与立场

| 讲者 | 身份 | 立场特征 | 对本综述的贡献 |
|---|---|---|---|
| Diana Hu | YC Partner，工程出身（Escher Reality CTO） | 从工程管理系统切入：closed loop、queryable、software factory | 闭环与可查询性的工程表述 |
| Tom Blomfield | YC GP，Monzo 创始人 | 组织理论化：罗马军团批判、loop 五层、"人在边缘" | 公司形态命题与 loop 语法 |
| Garry Tan | YC President & CEO | 个人实践派：GBrain/gstack 开源、"own your intelligence" | 记忆基础设施、组织即文件、学习纪律 |
| Charlie Warren | YC Visiting Partner | 服务公司运营派：variance、P&L、定价、build>buy | 新业务操盘手的经济账 |
| Jack Dorsey（被引用） | Block CEO | 三角色论（IC/DRI/AI-founder）、"公司本身要重建为智能层" | 组织角色来源 |
| Simon Willison（交叉） | 独立工程师/博主 | 对 Dark Factory 的成本与可复制性提出质疑 | 诚实对照面 |

### 1.3 一个共同的思想源头

四人都在反驳同一种流行误读：**"AI＝让每个人提效 20–30%"**。Diana Hu 称之为"broken way of thinking"（给旧工作方式换更大引擎）；Blomfield 说那是"last year's version"；Garry Tan 区分"autocomplete vs organizing a workforce"。共同替代命题：**AI 带来的是新能力（new capabilities），不是旧能力的加速度**——一个人能做过去一个组织的事，因此公司形态本身要重设计。

---

## 2. 逐篇深读

### 2.1 Diana Hu：把公司建成闭环操作系统（2026-04）

> 原文：`reference/yc-ai-native/yc-OX-...md`｜中文译本：[zh-cn/Diana-Hu-如何从零开始用AI建一家公司.md](../reference/yc-ai-native/zh-cn/Diana-Hu-如何从零开始用AI建一家公司.md)

**核心命题**：AI 不应是公司"使用的工具"，而应是公司"运行其上的操作系统"。每个重要流程都应被一个**智能闭环**捕获：捕获信息→喂回智能系统→随时间改进流程。

**关键机制**：
- **开环 vs 闭环**（控制论语言）：旧公司开环——做决策、执行、不系统测量结果；开环 inherently lossy。闭环自我调节：持续监控输出并调整流程以逼近目标。
- **queryable 公司**：整个组织对 AI 可读。每个重要动作产出 artifact；录会议（AI note taker）、最小化 DM/邮件、在所有沟通渠道嵌 agent；为营收/销售/工程/招聘/运营建自定义 dashboard。
- **实例**：engineering management＋sprint planning。agent 接 Linear tickets＋Slack 工程频道＋客户反馈（邮件/Pylon/GitHub）＋Notion/Docs 计划＋销售通话＋standup 录音→分析上一 sprint 实际交付与客户需求匹配度→进而**提议更可预测的 sprint 计划**。"end manager status roll-ups（超级 lossy）的时代结束了"。〔讲者观察：有团队 sprint 时间减半、产出近 10×——个人估计，未给测量协议〕
- **AI Software Factories**：TDD 的下一代——人写 spec＋定义成功的 tests，agent 生成实现并迭代到 tests 通过；人定义"建什么"并评判输出，代码是 agent 的工作。极端形态：repo 里**没有手写代码，只有 specs 和 test harnesses**（引 StrongDM）。
- **去 human middleware**：公司速度＝信息流速度；每去掉一层人工路由＝直接提速。引 Jack Dorsey/Block："保持原 org chart 就是完全错过了这次转变"。
- **三角色**（引 Dorsey）：IC（builder-operator，**不限工程师**——eng/ops/support/sales 人人 builds，带 working prototypes 来开会而非 pitch decks）；DRI（对结果负责的单名个人，"one person, one outcome, no hiding"）；AI-founder 型（仍亲自 build、coaching、lead by example）。
- **token maxing**：最大化 token 使用而非 headcount；"愿意承受不舒服地高的 API 账单，因为它替代的是更贵更臃肿的人头"。
- **conviction 不可外包**："You cannot outsource your conviction… 亲自坐在 coding agent 前用到打破自己关于'什么可能'的先验"。
- **创业公司优势**：无 legacy 系统、无 entrenched org chart、无需重训千人；存量公司只能靠 skunkworks（引 Mutiny）或承受"每改核心流程都可能弄坏正在工作的东西"。

**创始人可抄动作**：① 选一个流程画开环/闭环对照图；② 列出该流程的 artifact 清单（缺哪些记录）；③ 给一个内部报表写 spec＋tests 让 agent 生成；④ 自己连续一周每天用 coding agent 2 小时。

**局限**：10×/sprint 减半为讲者观察；software factory 的适用边界（安全关键软件）未展开——由 StrongDM/gstack 素材补。

### 2.2 Blomfield（batch talk）：公司＝递归自改进 loop 集合（2026-05）

> 原文：`reference/yc-ai-native/yc-Qf-...md`｜中文译本：[zh-cn/Blomfield-如何用AI打造一家自我改进的公司.md](../reference/yc-ai-native/zh-cn/Blomfield-如何用AI打造一家自我改进的公司.md)

**核心命题**：把公司重新想象为**一组递归、自改进的 AI loops**；做对的公司"睡觉时也在改进"。

**loop 五层语法**（本综述将其定为指南第 11 章的操作骨架）：

| 层 | 内容 | 例子 |
|---|---|---|
| sensor | 真实世界信号 | 客户邮件、support tickets、代码变更、退订、产品 telemetry |
| policy | 规则/决策层 | 能做什么、什么必须问人、什么必须留痕 |
| tool | 确定性执行 | 查数据库、看日历等 deterministic APIs（"Garry 的 code"） |
| quality gate | 质量门 | evals、确定性检查、安全过滤、高风险人审 |
| learning | 学习回流 | 系统与真实世界交互→拾取失败→回灌顶部 |

**"head explosion" 实例**（YC 内部，可复述）：先有 English-to-SQL 查询 agent（＝让 partner 提效 20–30% 的 sidekick："It's making me twenty or thirty percent more effective"）；后来在其上加**监控 agent**：夜间看白天所有查询的成功/失败→失败原因（缺工具？skills 文件要更新？缺 database view？缺索引？）→**写代码、提 merge request、agent review、merge、deploy**→次日人问同样的查询就成功了。"That's not just AI making you 20–30% more valuable. It is the AI going through this loop to figure out how to self-improve."

**其他 loop 实例**：产品 analytics→找漏斗最大摩擦→research best practices→上 A/B test→跑一周→选最优部署→循环（引 PostHog 同构）；客户建议→CPO/CTO 型 agent 做判断（丢弃 vs 符合 roadmap）→夜间写代码部署给客户。

**推论与做法**：
- **burn tokens, not headcount**：demo day 公司人均营收约为 18 个月前的 5×〔讲者估计〕；"很快约束你的将是 token 用量而非人头"。
- **token 用量测量的诚实边界**："blunt measure… obviously dumb and gameable at the extreme, but directionally correct"；**一旦变成排行榜/晋升依据就必被 game**。
- **middle management is done**：协调问题交给 AI；两角色＝IC＋DRI（他明确删掉 Dorsey 的第三角色）。
- **legible 三做法**：record everything（YC partner 邮件进数据库、每条 Slack/DM、office hours 全录）；"if it did not get recorded, it did not happen to your intelligence"；diarize/合成（不能把 10 万小时录音塞进 context）→**活手册**：Harj（Qf 官方 transcript 转写作 "Hajj"，同一人）用约 2000 小时 office hours 录音再生 150 页 user manual，"dramatically better"，且**每月自更新**（新建议与旧手册比对→纳入或丢弃）。
- **on-demand internal software**：Codex 5.5 已能 one-shot 多数内部 dashboard；运营团队坐在智能层上自建 dashboard/workflow；**这些软件 entirely disposable**——数据珍贵保存，软件可扔；模型一两个月变强就扔软件、用原始 instructions 再生成。"business context and skills are the valuable part; the software on top is ephemeral."
- **人在边缘**：高利害/高情绪时刻（创始人想拆伙）、伦理、新情境、销售对话（"sales conversations… a human being in the room for the next 20 years"）。
- **收尾之问**："If you were building your company today, would you start it in this shape? Most of you are small enough to build it right. So I don't think you have any excuse."

**局限**：演讲自留余地"I'm not sure anyone has a truly self-improving company in every function. I might be wrong. You might prove me wrong."；基于数百家 YC 公司观察。（常被归到本 talk 的"no one knows… very theoretical"开场白实际出自 Paris talk，见 §2.3。）

### 2.3 Blomfield（Paris）：扩展版＋quality gate 的关键修正（2026-08，自动字幕）

> 原文：`reference/yc-ai-native/yt-Z3JyAqh4ixg-...txt`｜中文译本：[zh-cn/Blomfield-构建与组织AI原生公司-巴黎自动字幕.txt](../reference/yc-ai-native/zh-cn/Blomfield-构建与组织AI原生公司-巴黎自动字幕.txt)（存疑处已加〔注〕）

相对 batch talk 的增量：
- **开场 caveat（全系列"诚实边界"的出处）**："the main caveat I want to start with is **no one knows how to do this**… this is **very theoretical**. It's based on hundreds of YC companies… lots and lots of people are trying things."（引用时应作 "very theoretical"，非 "largely theoretical"。）
- **罗马军团类比展开**：contubernium（8 人）→century（80 人）→嵌套层级、固定 span of control；"2000 年后我们还在跑同一种东西"。
- **human-as-gating-mechanism 批判**：问答 bot→轻量 agent→"agent 卡住回来找你"＝**你是 gating mechanism，你睡觉系统就停**。这是"AI-enhanced 天花板"的最清晰表述。
- **quality gate 应为对抗性第二模型而非人**："I'd argue probably should not be a human in all but the most extreme cases"——例：第二模型做 code review；检查 prompt injection；银行场景检查"是否在给金融建议"。**（与本项目"gate=系统级硬规则、违反即阻断不进人工"同构；人只留在极高风险点。）**
- **hill-climbing 统一观**：autoresearch（引 Karpathy）、PostHog 产品 loop、YC 查询 loop 都是 hill climbing——有可测终点→产生想法→测试→上坡保留下坡丢弃→"computer systems really good at this because they never stop"。
- **AI employee 配方**：给 agent 一台 VM＋tools（web search、内部目录、Slack 历史）＋**persistent file storage**（计划写盘、失败可 resume）＋写代码并执行的能力→对照计划调整重复→"now you've basically got an AI employee"（引 OpenClaw/Hermes 形态）。
- **loop 互相对话**→company brain 流行化（"有人穿 company brain T 恤"）；intelligence lives in the system 而非 spread throughout people；SOP 写下来的 vs 人脑里实际怎么做的差距＝价值所在。
- **投资人会议录音的双向挖掘**：录 founder 的投资人通话→告诉 founder 哪里讲砸了；同时聚合数百家公司的同一批投资人通话→**模拟特定机构/合伙人的提问风格**做 pitch 预演。"I absolutely know those investors are also recording this and pumping into their AI."
- **预测**：2026 底/2027 首批可能实现 YC 全流程 AI（读申请→选面试→面试→选资助→batch 建议→介绍投资人→review deck→debug pitch meeting）；"quite a lot of it working already"。〔讲者预测，非事实〕

**使用注意**：自动字幕含口语噪声与识别错误；引用关键句前对照视频复核。
**活手册数字核账**（对照 §2.2 消除表面矛盾）：Paris 里的"**500 页**"指**旧的** user manual（写了 15 年、"一大半五年后就不相关了"），"3–4 千小时"是**累计 6 个月**的 office hours 录音量；batch talk 里的"**150 页**"是**再生成的新手册**篇幅（基于 3 个月约 2000 小时）。两讲相容：旧 500 页过时手册→新 150 页再生成＋每月自更新，录音量随时间增长。

### 2.4 Garry Tan（Brain talk）：组织即文件＋记忆即生产基础设施（2026-07）

> 原文：`reference/yc-ai-native/aiengineer-eBUyTS7SzV4-...md`｜中文译本：[zh-cn/Garry-Tan-每家公司都需要一个大脑.md](../reference/yc-ai-native/zh-cn/Garry-Tan-每家公司都需要一个大脑.md)

**核心命题**：skills 组织 agent 工作、code 保存运营状态、**策展过的公司记忆**把每次完成的任务变成组织可复用的能力。

**关键机制**：
- **组织即文件四映射**：skill file＝有明确职责的员工；resolver table＝org chart（任务进来路由到相关指令，如改测试就加载 `tests.md`，而非全塞初始 context）；filing rules＝内部流程与合规；**trigger evaluation＝对路由行为的绩效考核**（"写下的职责不够，系统必须证明它遵循了"；essay 版给出 TypeScript 断言示例：路由加载的文件名必须与检查一致）。
- **人效案例**〔讲者转述＋essay 核注〕：Emergent（YC S24）公开launch 8 个月九位数 ARR（公司自述 $100M ARR 里程碑；早期 $15M ARR 时 15 人）；Retell $60M ARR（公司自述；35 人）。essay 明确核注：ARR 是年化口径非实收；"unprecedented across software/oil/railroads" 的 broader assertion 未被案例单独证明。
- **非工程职能也在写 skills**：YC media/events/finance 员工建 skill files＋cron jobs，包括从没开过终端的人；一名财务用内部 OpenClaw＋company brain 把约 100 个 Excel workbooks 合并成一个 app——**她的角色变成管理 agents，而非先成为程序员**。
- **计算分界**（本综述视为全素材最重要的工程判据之一）：latent space＝品味/判断/解读模糊请求（markdown steering）；deterministic space＝显式操作与状态保存（TypeScript/Erlang/Elixir 等）。**"A recurring source of bugs… putting work on the wrong side of this boundary."** 例：Startup School 6000 人排座——模型判断"谁该认识谁"，但 800 座×多维安排的状态必须在 context 之外；〔讲者推测：几百美元 token＋10 分钟 vs 一个月〕。
- **三本打开的书**：百万 token context≈1000 页≈三本哈利·波特同时打开；对照 Miller 1956（7±2）—— essay 核注 Miller 论文讲的是 task-dependent limits/chunking/recoding，**不是普遍七位上限**；组织靠 checklist/org chart/filing cabinet 协调超出脑容量的工作。**context engineering 决定当前任务打开哪三本书**。
- **library＋librarian**：RAG 只是 primitive（"把整个系统叫 RAG，如同把 Postgres 叫 B-trees"）；更难的责任＝决定什么进 knowledge wiki、enrich/link、promote 到 hot memory、file 为 cold reference、**事实冲突时仲裁**。"Being worth retrieving from is the product." GBrain＝"Postgres for agents"；个人 archive 约 22 万页（邮件/会议/20 年笔记，agent 写 agent 策展）；founder 危机邮件→agent 在他读完前已检索出历史对话＋三家类似 portfolio 公司的做法。
- **记忆卫生三责**：provenance（每条事实留来源）；contradiction checks（新信息撞旧知识要检测并解决）；pruning（human＋agent librarian 专职维护）。"Without curation… a garbage dump with excellent search"；坏 skill file 会**永久复利坏流程**。
- **skillify-after-correction 四步**：给任务→检查并纠正→**结果满意后**把完成的工作流变成 skill→复用而非再教。"asking for the same thing twice means the learning was not captured the first time." 时机关键：纠正之后才捕获，skill 才包含"让工作变好的那些纠正"。
- **蓝图**：thin team＋skills for repeatable work＋founder remains in the code＋company library＋personal AI that can use it；**第一周就开始让 library 复利**。GBrain MIT 免费；"OpenClaw 是 Ferrari、Codex 是 Honda，Codex 能做 90%"〔个人估计，无评测〕；可迁移的是原则不是 repo。
- **收尾**："Abundance is not a policy paper, it is shipped software."；父亲为罕见癫痫儿子建 8 万 markdown 文件研究库的案例（essay 核注：说明 research reach，不证明疗效）；挑战＝"write the test and ship the skill"。

### 2.5 Garry Tan（Own Your Intelligence）：所有权命题＋今晚就能做的五步（2026-08）

> 原文：`reference/yc-ai-native/yc-WX-...md`｜中文译本：[zh-cn/Garry-Tan-拥有你自己的智能.md](../reference/yc-ai-native/zh-cn/Garry-Tan-拥有你自己的智能.md)

**核心命题**：**intelligence 应该被拥有而非租用**。"personal AGI"＝跑在你自己基础设施上、读你拥有的记忆、执行你写的程序、**每天复利**的 agent；对照"corporate AGI you don't own"＝$20/月订阅、关 tab 即重置、公司 pivot 时你的助手"按别人的时间表被 lobotomy"。

**公式**：frontier model（租用、商品化、逐季变便宜）＋ your context（自有、独特）＋ harness（OpenClaw/Hermes/Claude Code/Codex）＝"a very fast version of you"。**"Model quality is rented, but your brain is owned."** 模型越强，你的 library 越值钱（"smarter reader extracts more from the same books"）——反驳"等下一代模型就不需要 harness"的 bitter-lesson 论。

**日常形态**〔讲者自述〕：醒来是 briefing 不是一堆邮件；会前 prep doc（对方是谁/上次说了什么/此后变化/该问什么）；午夜好奇的研究早上完成；世界事件被 agent 读过、交叉对照、归档。**compendium skill 实例**：为准备 Spinoza 开场，agent  overnight 读完三本传记约 1500 页→带日期年表＋三位传记作者分歧点＋带章节引用的 verbatim quotes＋"10 个最可讲述的时刻" ranked with delivery notes——"1,500 pages became a stage-ready story that I could edit"。gstack"123,000 stars"〔讲者自述，抓取时未核〕；架构 punchline＝"mostly skill files plus a browser… Markdown, not magic. Fat skills, thin harness."

**skill 示例**（ lightly redacted 原文意译）：会议录音落地→带说话人标签转写→抽出承诺/承诺人/期限→每个人名对照 library 交叉链接→摘要归档此处、全文归档彼处→**与已有信念矛盾时 flag 而非 override**。"If a smart intern could follow it, an agent can run it."→**"Markdown is actually code… the compiler is a language model."**

**五步 how-to**（原文顺序，逐条核 transcript）：
1. **今晚**：选 harness，在自己机器上跑 agent（任何主流 harness 都行，"concepts are the point, not any given repo"）。
2. **本周末**：开 library——**不是大档案，是一个 markdown 文件夹**：导出笔记/邮件；每个项目一页、每个合作者一页；写"只有你知道的事"（在共建什么/对方在意什么/你欠什么/上次说了什么）。"The only gate between you and this entire architecture is probably 24 hours."
3. **写第一个 skill file**：选"你每周都做、最讨厌的那件事"（报销/会议纪要/周报/竞对研究）；用_plain English_ 像给聪明朋友入职第一天那样讲给 agent；**让它做错→纠正→把每条规则/例外/"oh and also"写进去**；"That page is now an employee. Run it."
4. **接成 recurring job**（cron）："每早 7 点做这个/每周五总结那个"；"第一次醒来看到睡觉时完成的工作，你脑子里有个东西永久改变了"——**天不再是工作单元**。
5. **永远不做 one-off 工作**：任务结束让 agent skillify（GBrain 内有 skillify skill 可提取）；"If you have to ask for something twice, you failed."

**90 天复利曲线**〔讲者自述〕：week1 是玩具（library 薄、skills 笨、修比省多）→week4 飞轮咬合（agent 用你的 context 回答、晨间 job 产出你真读的东西、写第 3/4 个 skill）→week12 library 在你问完前就回答、十几个 skill 跑你曾恐惧的周事务、**一两个别人总想借的工具＝"在这个房间里就叫 startup"**。"Flat, flat, flat, then not. Most people quit in week 2."

**所有权教义（Maya 两版本，本 talk 的政治核心）**：同一批 40 个 skill file，两个相反未来，只取决于一个变量——**谁控制 repo**。版本一：文件在 Maya 自己的 repo，换工作带着走，"Every year she works, she compounds. That's ownership."；版本二：文件在公司 repo／公司 IT 政策下，Maya 离开时一无所有，公司继续运行她的判断而 commit history 里没有她的名字——"She didn't have a career. She had an extraction." 教义原话："**I believe skill files are yours. Own your skills because if you don't, your job becomes a skill file.**" 类比：工匠拥有工具才自由；工厂把织机收归 mill；知识工作者曾以为工具在脑子里没人能没收——**skill file 终结了这一点：认知第一次可被提取、存储、版本化、拥有**。"keep your brain and your skills in a repo you control from day one before any platform or any acquirer has an opinion about it."（Spinoza 1673 拒绝海德堡教授席＝"读了 terms of service 然后拒绝被收购"。）

**三个反驳的回应**（原文顺序）：① bitter-lesson 派"等下一代模型 harness 就过时"→模型越强差异化越移向 context，"weights are everyone's, library is yours"，每次发布＝对你已拥有的 workforce 免费升级；② "这不就是 RAG？"→"Sure. And Postgres is just B-trees." 检索是 primitive 不是 product；难的是写什么/enrich/link/hot-cold 分层/冲突仲裁——"Being worth retrieving from is the product"；③ **最值得尊重的反驳：全生活进一个系统，泄露怎么办？**→"那正是它必须属于你的原因"：自有 infra/自有 repo/自有 keys；对照默认态并非隐私——"你的生活已散在 10 个云上、激励与你相反、除你之外人人可搜"；"**I didn't create the risk by consolidating my context. I took custody of it. Custody is the security model.**"

**创始人可抄动作**：今晚跑 agent；周末建一个文件夹；每次纠正后 skillify；给每条事实留来源；设 librarian 职责（哪怕是你自己每周 30 分钟）。

### 2.6 Charlie Warren：AI 原生服务公司的操盘手册（2026-06）

> 原文：`reference/yc-ai-native/yc-Rk-...md`｜中文译本：[zh-cn/Charlie-Warren-如何打造AI原生服务公司.md](../reference/yc-ai-native/zh-cn/Charlie-Warren-如何打造AI原生服务公司.md)

**核心命题**：下一代最大公司可能不是软件公司，而是**从零重建的服务公司**（保险、律所、税务、审计、部分医疗/物流）——AI 做大部分工作，**卖 outcome 而非 copilot**。市场规模万亿美元级；"这个机会两年前还不存在"。

**选市场四特征**：
1. **low trust**：工作本就外包、客户只关心最终产物→你替代的是 vendor，不是要求客户改变行为（"showing up where the budget already lives"）。
2. **low judgment at task level**：拆块后大多数步骤可自动化，判断集中在少数 human-in-loop 点；若每块都需要真判断→无法 scale。
3. **high intelligence threshold**：整体工作要够难——难到"模型＋人"才能交付客户接受的结果（与 2 不矛盾：任务级低判断≠整体低智力）。
4. **regulation can be good**：监管抬高门槛与护城河（例：Panacea 做 FDA  regulatory 服务，雇资深 FDA 顾问＋AI 平台）。

**两个测试**：
- **Sam Altman test**：模型变强时，你的服务变强还是被模型商品化？要在前者。
- **honesty check**：留人是因为工作真需要判断，还是在**补产品缺口**？"don't paper over product shortcomings with actual humans."
- 避开：设备与现场劳动（软件毛利数学不适用，"leave to robotics founders"）。

**创始团队三属性**：domain fluency（直接经验最好，习得也可——"you have to bleed credibility"）；model fluency（知道前沿模型今天能做什么、设计产品 ride the curve）；operational rigor（variance/throughput/cycle times/SOPs——"the product is an operation"，例：General Legal Team 把 shift work 整合进客户服务以压 cycle time）。

**产品观（与软件相反）**：**human is the interface of the customer, not the product**；产品帮人非线性 scale。
- operations mindset：找瓶颈、为瓶颈而建；**throughput 与 cycle time 是产品指标**，像 DAU 一样天天盯。
- **variance 是 existential problem**："Customers will fire you for variance faster than… slower or… more expensive." 不一致→信任毁→churn。
- humans-in-loop 必须**非线性** scale（营收随人头线性涨＝大问题）；in-loop 的人也是你的用户，要让他们喜欢软件。
- "okay to do things that don't scale at the very beginning, but eventually you really do need to scale. **Automating the process is the product.**"

**销售与客户成功**：
- **early demand trap**：早期容易签一堆 pilot→压垮交付能力→被迫用人堆→产品建不出来。**"cap your first pilot customers to a small handful."**
- **the pilot is the product**：前几个客户别过早标准化，用 pilot 学习"AI 独特杠杆点 vs 显然自动化点"。
- **卖 outcomes 不卖 seats/tokens**。
- 定价：per-unit（per return/claim/loan，最清晰）；outcome-based（激励对齐但难预测；Panacea 按完成的 consultant study 计价 vs 行业小时计费）。**两个避免**：cost-plus（永久封死 upside）；straight-line undercutting（显得便宜低质）。**Price on value.**

**P&L  walkthrough**：
- revenue：签约容易，**能否重复交付**才是问题；早期月度 spiky 正常，好产品/流程会平滑。
- **COGS 三件套**：model costs＋hosting costs＋humans-in-loop——**每件套一个数字、一条趋势线、一个 owner**；"deeply suspicious of zero/negative margin pilots"（可学习，别上瘾）。核心赌注＝产品越建 COGS 越低＝**AI operating leverage**。
- OPEX：R&D＋sales＋G&A（常规）。
- operating income：会比预期更早被以此评判。
- **机会结构**：传统服务公司毛利顶到约 30%；纯软件/agent 公司毛利更高但 TAM 更小；AI 服务公司的赌注＝**用 operating leverage 在 2–3 倍于软件的市场上拿到接近软件的毛利（50%+）**；"trajectory has to be believable"。

**build > buy**：买现存服务公司加 AI"almost never works"——**你买不到 product-market fit**；legacy 的指标/招聘/绩效预期不会因加 AI 而改变；唯一像样理由＝快速拿监管牌照（如保险 licensing）。

**局限**：明确面向"thinking about starting a company, not… already running one"；案例数字多为 YC 公司自述。

### 2.7 gstack README：eval 驱动的技能管理（2026-11 测量）

> 原文：`reference/yc-ai-native/garrytan-gstack-README.md`｜中文译本：[zh-cn/Garry-Tan-gstack-README.md](../reference/yc-ai-native/zh-cn/Garry-Tan-gstack-README.md)（评测数字逐项保真）

**核心命题**："ship agent-written code you can trust"——review 抓 blocking bugs、guard 抓 destructive commands、PR 自带证据；**公开对拍裸模型基线，删掉不赢的 skills**。

**可引用测量**〔README 自述，含 caveats〕：
- `/gstack-ship` review panel 抓 **78.9%** 植入 bug vs 单次 plain read **42.2%**（Claude Opus 5.5，2026-11-23；30 个真实 PR×3 trials×90/arm；+36.7pp，95.2% range +24.6~+48.7）；成本 $1.60 vs $0.66/run（≈2.4×）。GPT-6.2 Sol 上 +13.3pp 但区间跨零。**预注册主测试（11-22）对照"两次 plain read＋第二模型 reviewer"时，panel 未证明更优**——README 主动披露。
- destructive guard 抓 **98.1%**（254,322 条 Bash 回放；948 条 destructive 中 930；误报 0.39%）；caveat：98% destructive 来自 Terminal-Bench 2 容器 sysadmin；headless 下确认变 warning，仅 hard block 仍生效。
- `/review` blocking 标记 +22.6pp（42 个已知 blocking bugs；caveat：**41/42 来自 gstack 自身历史 review＝home-field bias**；11-27 follow-up pilot 中流程跑不稳：Opus 5.5 在 20 次 review 中 0 次完成全序列——12-01/02 修复后**尚未复测**）。
- **"We delete what loses"**：`/investigate` 因对照评测无可测增益被删；`/cso` 因裸 prompt"audit this repo for security problems"三次里报出更多真实 advisory 被删。

**对指南的意义**：这是"断言先行＋eval-and-delete"的工业级样本——**技能不是写完就永久资产，是要持续对拍基线、不赢就删的活资产**；且 caveats 全披露的写法本身就是诚实纪律的模板。

---

## 3. 跨篇综合：给创始人的 12 条主张（含解读与验证方式）

| # | 主张 | 来源 | 创始人解读 | 建议验证方式 |
|---|---|---|---|---|
| 1 | 公司＝递归自改进闭环＋大脑＋边缘的人 | Blomfield×2/Diana/Garry | 目标态不是"上了多少工具"，而是"多少核心流程在闭环里" | 数 loop 覆盖率；画开环/闭环对照 |
| 2 | loop 五层：sensor/policy/tool/gate/learning | Blomfield | 每个流程改造都填这张五层卡 | 五层卡评审；缺层＝设计缺陷 |
| 3 | 没被记录＝对 AI 没发生 | Blomfield/Diana | 记录率是地基指标；禁私聊 DM 是组织决策不是技术决策 | 抽查一周动作的 artifact 覆盖率 |
| 4 | quality gate 优先对抗模型/硬规则，人只留极高风险 | Blomfield Paris＋本项目 gate 纪律 | 把人审当默认 gate＝你睡觉系统就停 | 统计 gate 中人工占比与阻断率 |
| 5 | 数据/skills 珍贵，内部软件可丢弃 | Blomfield/Garry | 别先建平台；为每个活动生成一次性工具 | 记录"再生成 vs 维护"成本对比 |
| 6 | 组织即文件；路由要被评测 | Garry | skill=员工、resolver=org chart；写职责不够要证明遵循 | trigger evaluation 用例集 |
| 7 | 记忆卫生＝生产基础设施（provenance/矛盾/pruning） | Garry×2 | 设 librarian 职责；坏 skill 复利坏流程 | 抽查事实来源率；矛盾仲裁日志 |
| 8 | skillify-after-correction；问两次＝失败 | Garry | 学习捕获率是复利引擎 | 统计重复请求次数/技能新增数 |
| 9 | 判断在模型、状态在代码 | Garry×2（与 Anthropic/multiplierai 同构） | 放错边＝大多数 agent 失败根源 | 缺陷归因分类（latent vs deterministic） |
| 10 | IC＋DRI；中层管理消失；人在边缘 | Diana/Blomfield/Dorsey | 一个名字一个结果；销售/高利害留人 | 决策权矩阵；委员会数量 |
| 11 | burn tokens not headcount；token 禁做 KPI | Diana/Blomfield | token 预算是运营预算；排行榜必被 game | 人均营收趋势＋token/单成本 |
| 12 | variance 是服务公司生死线；COGS 三件套各设 owner；build>buy | Warren | 不一致比慢/贵更致命；买 legacy 加 AI＝陷阱 | 同型单据输出一致性抽检；单件经济账 |

---

## 4. 经济账专章：token 经济学与三个成本锚

1. **YC 方向性命题**：token 替代 headcount（demo day 人均营收 5×〔讲者估计〕）；"uncomfortably high API bill" 替代更贵人头（Diana）。
2. **极端锚（Dark Factory）**：StrongDM 规则之一——"If you haven't spent at least **$1,000 on tokens today per human engineer**, your software factory has room for improvement"〔StrongDM 自述，经 Simon Willison 转引〕。Simon 的质疑：若真等于每工程师每月 +$20,000，这就变成**商业模式问题**——你的产品利润够不够养这种开发方式？且竞争对手几小时就能 clone 你的新功能。
3. **个人锚（对照面）**：Simon 自述 $200/月 Claude Max 已够实验各种 agent patterns——"but I'm also not running a swarm of QA testers 24/7"。**结论：成本锚取决于你要不要 24/7 无人验证 swarm；中小公司从个人锚起步，按 loop 价值升级。**
4. **多 Agent 的 token 经济学**〔Anthropic 官方〕：agent≈聊天 4× token；多 agent≈聊天 **15×**；token 用量解释 BrowseComp 80% 性能差异；多 agent 比单 Opus 4 高 **90.2%**（内部研究 eval）→**只有任务价值够高才付得起**；共享上下文/强依赖任务（多数编码）不适合多 agent。
5. **服务公司 P&L**（Warren）：COGS＝模型＋托管＋人，各设 owner/趋势线；AI operating leverage＝产品越建 COGS 越低；目标轨迹＝服务业 TAM×软件业毛利；零/负毛利 pilot 可学习别上瘾。
6. **给创始人的预算纪律**：先算**单件经济账**（每单/每 return/每 claim 的模型+托管+人成本与售价），再谈 loop 化；token 预算按 loop 分级（S0 高预算实验、S2 按单件成本封顶）；**任何 token 指标不进个人 KPI**。

---

## 5. 组织与角色专章

- **角色收敛**：Dorsey 三角色（IC/DRI/AI-founder）→Blomfield 两角色（IC/DRI，删第三）→共同点：**人人 builder、单名问责、无委员会**。
- **中层管理的消失条件**：不是"裁掉经理"，而是**信息路由被智能层接管后协调岗位失去存在理由**；前提是 legible＋artifact-rich（Diana："if your company is queryable… you should have almost no human middleware"）。
- **人的保留区**（Blomfield/Diana/Warren 交集）：高利害/伦理/新情境/信任/共情/销售谈判/最终问责；Warren 补充：**判断集中少数点**且要诚实区分"真判断 vs 补产品缺口"。
- **创始人自身**：conviction 不可外包（Diana）；founder remains in the code（Garry）；AI-founder 型 lead by example（Dorsey via Diana）。
- **存量公司的组织路径**（YC 不覆盖、本系列补位）：skunkworks 独立小队（Mutiny 例）→逐段置换→档位制 S0–S3（见指南第 14 章）；沟通口径＝"单据即契约、换壳不换语言"。
- **岗位焦虑对冲**：Garry 的 Maya 案例（judgment 坐磁盘、换工作带着走）＋"abundance is shipped software"；Blomfield 的"人在边缘"叙事——**把"被替代"重述为"被放大"**，但必须配合真实的决策权与利益安排（指南第 13 章）。
- **skills 所有权政策（创始人必答题）**〔材料 Garry Maya 两版本〕：同一批 skill file 在员工自有 repo＝复利与自由；在公司 repo 且员工离开一无所有＝"extraction"。**公司必须明文定 skill 归属与携带政策**（个人 skill 归个人／公司流程 skill 归公司／混合 skill 的许可与署名），否则 legible＋skillify 会在组织内制造认知剥夺感与法律纠纷。指南第 9 章公约已含此条。

---

## 6. 基础设施与记忆专章：把 YC 主张映射到工程栈

YC 讲"library＋librarian＋VM＋skills"，工程界讲六层栈（O'Reilly《The AI Agents Stack 2026》，存档 `reference/domain-roadmaps/`）。映射如下（指南第 8 章展开）：

| O'Reilly 六层 | YC 对应物 | 中小公司起步选择 |
|---|---|---|
| L1 Models & Inference | "model quality is rented" | 单一 frontier API 起步；路由分层（简单→小模型） |
| L2 Protocols & Tools | Garry 的 tools/browser；Blomfield 的 tool layer | MCP 接现有系统；工具最小可行集（Anthropic 上下文工程纪律） |
| L3 Memory & Knowledge | **library＋librarian**；三层 tier（in-context state/检索/持久记忆） | 一个 markdown 文件夹＋单一事实源 DB；先设计记忆架构再选框架 |
| L4 Frameworks & SDKs | harness（OpenClaw/Codex/Claude Code） | 先单 agent 跑通；编排按需（PocketFlow/LangGraph/CrewAI） |
| L5 Eval & Observability | trigger evaluation；gstack 对拍；Blomfield 监控 agent | 20 条断言起步；每次部署跑 eval；全链路 trace |
| L6 Guardrails & Safety | policy layer＋quality gate | **guard 放在 tool-call 层而非 output 层**（O'Reilly 三共性之一） |

O'Reilly 的三条"过关团队共性"（可直接做自查清单）：① evals on every deploy, not once a quarter；② guardrails at the tool-call layer, not the output layer；③ memory architecture designed, not inherited from framework defaults。其警告：多数团队"no evals, output-only filtering, system prompt grows until context chokes"；**先 ship 一个能工作的单 agent，再谈多 agent**（"They design multi-agent architectures before they've shipped one agent that works"）。

---

## 7. 创始人行动清单（按时间尺度）

**今晚（2 小时）**
1. 选一个 harness，在自己机器上跑一个 agent 完成一件真实小事。
2. 建一个 markdown 文件夹：每个在跑项目一页、每个关键合作者一页，写"只有你知道的事"。
3. 给这件小事写 3 条验收断言（含 1 条对抗）。

**本周末（1 天）**
4. 把本周纠正过的一次 agent 工作 skillify（含纠正本身）。
5. 选一条高摩擦单据/流程，画开环现状图＋数 handoff。
6. 导出邮件/会议记录进 library；给每条事实补来源字段。

**本月（4 周）**
7. 为该流程填 loop 五层卡；quality gate 先上硬规则＋对抗模型，人只留红线点。
8. 写 20 条断言（高频/边界/对抗）；跑通最小 PoC；mock 不进成绩单。
9. 设单件经济账：COGS 三件套各设 owner；定 per-unit 或 outcome 定价假设。
10. 指定 librarian（可兼任）：每周 30 分钟 pruning＋矛盾仲裁。
11. 试点客户/用户限量（early demand trap）；每周复盘 variance 抽检。

**本季（90 天）**
12. 过闸后扩面；把第二条流程接入同一 library 与 skills 库（复利检验：第二单是否更快）。
13. 建夜间监控 loop：白天失败→提案→人审门禁→合入（先 S2 标准车道）。
14. 组织动作：DRI 名单上墙；委员会解散清单；token 预算按 loop 分级（不进 KPI）。
15. 对 YC 主张做自测对照（§8），把结论写进公司自己的基线文档。

---

## 8. 局限、风险与验证对照表

| YC 主张/数字 | 性质 | 风险 | 我们的验证方式 |
|---|---|---|---|
| 400×/1000× 个人产出 | 讲者个人估计，无测量协议 | 误当基线承诺 | 自测：同任务前后耗时/产出对照，披露口径 |
| demo day 人均营收 5× | 讲者估计 | 选择偏差（YC 样本） | 用自己公司人均营收趋势对照 |
| Emergent/Retell ARR 与人数 | 公司自述＋essay 核注（ARR≠实收） | 口径误读 | 引用连带 ARR 口径与人数来源 |
| sprint 减半/10× | 讲者观察 | 无对照 | 试点前后 sprint cycle time 自测 |
| $1,000/token/工程师/日 | StrongDM 自述（Dark Factory 极端） | 成本不可复制 | 从 $200/月个人锚起步；按 loop 价值升级 |
| gstack 78.9%/98.1% | 预注册评测但含 home-field bias/未复测修复 | 过度泛化 | 引用连带 caveats；自己用例集复跑 |
| "middle management is done" | 组织论断 | 存量公司硬套引发动荡 | 档位制＋skunkworks 渐进；决策权矩阵先行 |
| 2026 底 YC 全流程 AI | 讲者预测 | 当事实引用 | 标注预测；不作为规划依据 |
| Paris 自动字幕 | 识别可能有误 | 引句失真 | 关键句对照视频复核 |
| 整体方法论 | Blomfield（Paris 开场，自动字幕）："no one knows how to do this… this is very theoretical" | 当成熟最佳实践 | 指南每章"红线＋自测"体例对冲 |

**结构性空位（本系列指南补位）**：YC 面向新建公司；**存量中小企业的迁移路径、流程重设计语法、业务输出验证纪律、监管/合规细节**不在其覆盖内——分别由指南第 5/6/12/14 章与 `reference/ai-native/` 正典素材补。

---

## 9. 阅读顺序与素材索引

**给创始人的 90 分钟路径**：
1. Warren（Rk，11 分钟视频/本文 §2.6）——先算账与选市场；
2. Diana Hu（OX，10 分钟/§2.1）——闭环与 queryable；
3. Blomfield batch（Qf，本文 §2.2）——loop 五层与 legible；
4. Garry Brain essay（§2.4）——组织即文件与记忆卫生；
5. Garry WX 的 how-to 段（§2.5）——今晚五步；
6. gstack README 的 Measured 段（§2.7）——eval 纪律；
7. Paris（§2.3）与 Simon Willison 对照（`reference/domain-roadmaps/strongdm-software-factory-simonwillison.md`）——成本与边界。

**素材索引**：见 `reference/yc-ai-native/README.md`（7 件＋抓取脚本＋**zh-cn 中文译本 7 件**＋诚实登记）；交叉：`reference/ai-native/`（14 件，亦含 zh-cn 译本）、`reference/domain-roadmaps/`（O'Reilly 六层栈、StrongDM/SimonWillison、Dashly 营销 11 案例）。**只读英文吃力的读者**：本文 §2 各小节头部已注对应译本链接；引用关键金句时可"中文读意、英文核句"。

## 10. 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-12 | 初版：7 件一手逐篇深读＋12 条跨篇主张＋经济账/组织/基础设施三专章＋行动清单＋验证对照表 |
| v1.1 | 2026-12-12 | **中文译本引用**：`reference/yc-ai-native/zh-cn/` 7 件译本落盘（金句中英对照/评测数字保真/自动字幕存疑标注），头部素材行＋§2 各节＋§9 索引加链接，明确"〔材料〕以英文原文为准"；**review 修正三处**：①"no one knows… very theoretical"系 Paris talk 开场（自动字幕原话 "very theoretical"，非 "largely theoretical"），§0.7/§2.2 局限/§8 表归位改注，§2.3 增开场 caveat 条目（yc-ai-native/README 联动修正）；②§2.3 增活手册数字核账（Paris 500 页＝旧手册/3–4 千小时＝6 个月 vs batch 150 页＝新手册/2000 小时＝3 个月，两讲相容）；③§2.2 Harj/Hajj 转写差异加注＋sidekick 提效数字核正（10–20%→20–30%，Qf 原话 twenty or thirty percent）；配套行更新（44 号已升 v1.0 全章稿，补 45 号链接） |
| v1.2 | 2026-12-12 | zh-cn 译本更名为中文文件名（"讲者/项目-中文译题"式，如 `Garry-Tan-拥有你自己的智能.md`），本文 §2 七处链接与 §9 索引同步；英文原名↔中文译名映射以 `reference/yc-ai-native/README.md` 译本表为准，各译本头部保留英文源路径可回溯 |