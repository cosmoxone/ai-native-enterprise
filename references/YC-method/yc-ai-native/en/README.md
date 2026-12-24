# YC AI-Native 公司资料库（第四轮补充，2026-12-12）

> 配套指南提纲：[`docs/42-AI-Native转型落地指南提纲.md`](../../docs/42-AI-Native转型落地指南提纲.md)
> 用途：为《AI Native 转型落地指南》（读者=中小/创业公司创始人与业务负责人）补充 **YC 一手组织方法论**。
> 使用纪律：沿用 `reference/README.md`——吸收方法论不搬代码；引用注明出处；**YC 演讲中的倍数/营收数字多为讲者个人估计，采纳前一律三态标注（材料原文/推断/待验证）**。

## 索引（7 件，全部一手或官方授权转载）

| # | 文件 | 来源 | 讲者/日期 | 形态 | 核心贡献 |
|---|---|---|---|---|---|
| 1 | `yc-OX-how-to-build-a-company-with-ai-from-the-ground-up.md` | [YC Library OX](https://www.ycombinator.com/library/OX-how-to-build-a-company-with-ai-from-the-ground-up)（youtu.be/EN7frwQIbKc） | Diana Hu（YC Partner）2026-04-24 | 官方全文 transcript | AI=公司操作系统而非工具；开环→闭环；queryable 公司；software factory；去 human middleware；IC/DRI/AI-founder 三角色；token maxing；创始人亲自建立 conviction；创业公司无包袱优势 |
| 2 | `yc-Qf-how-to-build-a-self-improving-company-with-ai.md` | [YC Library Qf](https://www.ycombinator.com/library/Qf-how-to-build-a-self-improving-company-with-ai) | Tom Blomfield（YC GP）2026-05 | 官方全文 transcript | **公司=递归自改进 AI loop 集合**；loop 五层（sensor/policy/tool/quality gate/learning）；夜间监控 agent 自动提 PR 修失败查询；record everything；user manual 月度自再生；software 可丢弃、context/skills 珍贵；人在边缘 |
| 3 | `yt-Z3JyAqh4ixg-blomfield-paris-transcript.txt` | [YouTube Z3JyAqh4ixg](https://www.youtube.com/watch?v=Z3JyAqh4ixg)（Startup School Paris） | Tom Blomfield 2026-08-14 | **自动字幕**（yt-dlp en-orig，去重清洗；口语噪声保留） | Qf 的扩展版：罗马军团层级批判；quality gate 应为对抗性第二模型而非人；hill-climbing 循环；VM+工具+持久文件+写代码=AI employee；loop 互相对话→company brain；投资人会议录音双向挖掘；"no one knows how to do this" 诚实声明 |
| 4 | `yc-WX-garry-tan-own-your-intelligence.md` | [YC Library WX](https://www.ycombinator.com/library/WX-garry-tan-own-your-intelligence)（youtu.be/eRrc1pUY5oU） | Garry Tan（YC CEO）2026-08-06 | 官方全文 transcript | **own your intelligence**：模型租用+上下文自有+harness；personal AGI；library+librarian（GBrain 22 万页）；记忆卫生三责（provenance/矛盾检查/ pruning）；**skillify-after-correction**（问两次=失败）；markdown is code；fat skills thin harness；latent vs deterministic 计算分界；从一个文件夹起步（24 小时门槛） |
| 5 | `aiengineer-eBUyTS7SzV4-garry-tan-brain.md` | [ai.engineer 官方 talk 页 markdown](https://ai.engineer/talks/eBUyTS7SzV4-every-company-should-have-brain)（youtu.be/eBUyTS7SzV4） | Garry Tan 2026-07-17（AI Engineer World's Fair） | 官方 essay+transcript（含编辑核注） | **组织即文件**：skill=员工/resolver=组织架构图/filing rules=流程合规/trigger evaluation=路由绩效考核；Emergent/Retell 人效案例（ARR 口径核注）；财务员工 100 个 Excel→1 app；"write the test and ship the skill" |
| 6 | `yc-Rk-how-to-build-an-ai-native-services-company.md` | [YC Library Rk](https://www.ycombinator.com/library/Rk-how-to-build-an-ai-native-services-company)（youtu.be/gSNFJbgoaHI） | Charlie Warren（YC Visiting Partner）2026-06-03 | 官方全文 transcript | **AI 原生服务公司 playbook**：市场四特征（低信任已外包/任务级低判断/高智力门槛/监管即护城河）；Sam Altman test；**variance=生存级风险**；throughput/cycle time 是产品指标；human-in-loop 必须非线性缩放；early demand trap；卖结果不卖席位；定价（按件/按结果，禁 cost-plus 与直线降价）；P&L：COGS=模型+托管+人，各要有 owner 与趋势线；AI operating leverage；**build > buy** |
| 7 | `garrytan-gstack-README.md` | [github.com/garrytan/gstack](https://github.com/garrytan/gstack)（MIT） | Garry Tan 个人仓库，2026-12 抓取 | README 全文 | **eval 驱动的技能管理实证**：review panel 78.9% vs 42.2% 植入 bug 捕获（预注册评测+成本/次）；destructive guard 98.1% 捕获/0.39% 误报；**"we delete what loses"**（评测不赢基线的 skill 直接删）；caveats 全披露（home-field bias 等） |

抓取工具：`extract_yc.py`（从 YC library 页面 `page=` JSON 属性提取官方 transcript，可复跑）。
自动字幕清洗：vtt→去时间轴/去重/去标签（Paris 一件）。

## 中文译本（`zh-cn/`，2026-12-12 新增）

7 份英文原文已全部译为中文，置于 `zh-cn/`，**文件名采用"讲者/项目-中文译题"式命名**（Paris 转录保持 .txt）；英文原名↔中文译名映射见下表，各译本头部"原文："行保留英文源路径可回溯。译法约定：全文忠实不删减；URL/代码块/命令行/人名/产品名保留英文；关键金句首现附中英对照；gstack 评测数字逐项保真（含全部 caveats）；自动字幕件在语义明确处顺译、存疑处标〔注：原转录疑误〕。
**引用纪律**：43 号综述与 44 号指南的〔材料〕标注仍以英文原文为准，译本供中文快速阅读与校对辅助。

| # | 原文 | 中文译本 |
|---|---|---|
| 1 | `yc-OX-...ground-up.md` | [zh-cn/Diana-Hu-如何从零开始用AI建一家公司.md](zh-cn/Diana-Hu-如何从零开始用AI建一家公司.md) |
| 2 | `yc-Qf-...self-improving-company-with-ai.md` | [zh-cn/Blomfield-如何用AI打造一家自我改进的公司.md](zh-cn/Blomfield-如何用AI打造一家自我改进的公司.md) |
| 3 | `yt-Z3JyAqh4ixg-blomfield-paris-transcript.txt` | [zh-cn/Blomfield-构建与组织AI原生公司-巴黎自动字幕.txt](zh-cn/Blomfield-构建与组织AI原生公司-巴黎自动字幕.txt) |
| 4 | `yc-WX-garry-tan-own-your-intelligence.md` | [zh-cn/Garry-Tan-拥有你自己的智能.md](zh-cn/Garry-Tan-拥有你自己的智能.md) |
| 5 | `aiengineer-eBUyTS7SzV4-garry-tan-brain.md` | [zh-cn/Garry-Tan-每家公司都需要一个大脑.md](zh-cn/Garry-Tan-每家公司都需要一个大脑.md) |
| 6 | `yc-Rk-...ai-native-services-company.md` | [zh-cn/Charlie-Warren-如何打造AI原生服务公司.md](zh-cn/Charlie-Warren-如何打造AI原生服务公司.md) |
| 7 | `garrytan-gstack-README.md` | [zh-cn/Garry-Tan-gstack-README.md](zh-cn/Garry-Tan-gstack-README.md) |

## 总结：YC 学派的核心主张（跨 7 件归纳）

1. **公司形态命题**：AI-native 公司不是"用 AI 的公司"，而是**一组递归自改进闭环 + 一个公司大脑 + 边缘上的人**。层级制（罗马军团）存在的唯一理由是"人脑只能持 7 件事、信息要靠人路由"——这个前提已失效。（Blomfield×2、Diana Hu、Garry Tan）
2. **闭环五层语法**：sensor（真实世界信号）→ policy（规则/审批/留痕）→ tool（确定性 API/代码）→ quality gate（评测/对抗模型/高风险人审）→ learning（失败回流改系统）。**整环无人干预时，公司睡觉也在变好**。（Blomfield）
3. **可查询性（legible/queryable）是地基**：没被记录的事=对 AI 没发生过。录一切会议、禁私聊 DM、每个动作产 artifact；再 diarize/合成成"活手册"（YC 用 2000-4000 小时 office hours 再生 150 页 user manual 并月度更新）。（Diana Hu、Blomfield）
4. **资产观颠倒**：**数据/上下文/skills 是珍贵资产，内部软件是一次性耗材**——模型变强就扔掉再生成。不要先建平台。（Blomfield、Garry Tan）
5. **组织即文件**：skill file=有职责的员工；resolver table=组织架构图；filing rules=流程合规；**路由本身要被评测**（trigger evaluation=绩效考核）。markdown is code，会写清楚指令就会编程。（Garry Tan）
6. **记忆卫生=生产基础设施**：provenance（每条事实留来源）、矛盾检查（新信息撞旧知识要仲裁）、librarian 专职 pruning。无人策展的大脑=搜索很好的垃圾场，坏 skill 会永久复利坏流程。（Garry Tan×2）
7. **学习纪律**：纠正完工作后**把纠正过程 skillify**；"同一件事问两次=第一次学习没被捕获"。先一个文件夹一个书架，不建仓库。（Garry Tan）
8. **计算分界**：判断/品味/模糊意图→latent space（模型+markdown  steering）；算术/SQL/状态/排座→deterministic space（代码+数据库）。**放错边是几乎所有 agent 失败的根源**。（Garry Tan×2，与 Anthropic workflow/agent 判据、multiplierai deterministic/judgment 分界同构）
9. **组织三角色→两角色**：IC（人人都是 builder，带原型来开会）+ DRI（一个名字一个结果，禁委员会）；中层管理消失；人在边缘做高利害/伦理/新情境/信任/销售。（Diana Hu 引 Jack Dorsey 三角色；Blomfield 删第三角色）
10. **经济命题**：burn tokens not headcount（demo day 人均营收 5×）；token 用量是方向性信号**绝不能做 KPI 排行榜**（必被 game）；创始人必须亲自用 agent 打破自己的先验，**conviction 不可外包**。（Diana Hu、Blomfield）
11. **服务公司经济学**（对中小/创业最实用）：variance 比慢和贵更致命；COGS 三件套各设 owner；按件/按结果定价；AI operating leverage 把服务业毛利推向软件水平；**买legacy服务公司加AI=陷阱**（除监管牌照）。（Charlie Warren）
12. **验证纪律的工业级样本**：gstack 用预注册评测比较 skill 组合与裸模型基线，公布成本与 caveats，**删掉不赢的 skill**——与本项目"断言先行/四层核验/mock 不进成绩单"完全同构，可直接引为指南证据。（gstack README）

## 与既有素材的关系（四学派合流）

| 学派 | 代表 | 给指南什么 | 缺什么 |
|---|---|---|---|
| YC 组织/闭环学派 | 本目录 7 件 | 目标态公司形态、loop 语法、legible、组织即文件、经济账 | **不讲存量公司怎么迁**（Warren 明说 aimed at people starting a company）；不讲流程重设计语法；业务输出验证纪律弱（gstack 只覆盖代码） |
| 工程正典学派 | Anthropic/OpenAI（`reference/ai-native/`） | workflow vs agent 判据、五模式、guardrails 七类、上下文工程 | 不讲组织与经济 |
| 流程重设计学派 | Eraneos/multiplierai/unite.ai | outcome-backward、13 积木、维度压缩、handoff | 不讲闭环自改进与记忆资产 |
| 交付验证学派（本项目） | 远海 21 件产物 + `skills/ai-native-poc` + `fde5` | 断言先行、档位制 S0-S3、PoC 链、四层核验、单据即契约 | 缺 SMB 实证样本与成本数据 |

**指南的差异化空位**：YC 回答"公司应该长什么样"，正典回答"agent 怎么搭"，Eraneos 回答"流程怎么拆"，**我们回答"一家已有业务的小公司如何一步一步长过去、且每一步可验收"**——存量转型路径（档位制+过闸）是 YC 明确不覆盖的部分。

## 诚实登记（未采/局限）

- 二手综述未归档（仅线索）：startuphub.ai 两篇（2026-05-21 Blomfield 综述、2026-07-17 Garry Tan 综述）、ahmxdd.github.io 博客、claude.com《The founder's playbook: Building an AI-native startup》（Anthropic 出品，HN 48566832）——需要时再采。
- Paris 一件为**自动字幕**，口语噪声与识别错误保留，引用关键句前需对照视频复核。
- YC 讲者倍数（400×/1000×/5×人均营收/Emergent 九位数 ARR 等）为个人估计或公司自述，**指南中不得充当基线数字**；gstack 评测自带 home-field bias 等 caveats，引用时连带披露。
- Blomfield 开场声明（Paris talk，自动字幕）："no one knows how to do this… this is very theoretical. It's based on hundreds of YC companies"——指南引用 YC 主张时保留此不确定性口径（注意原话是 very theoretical，非 largely theoretical；batch talk 的对应 caveat 是 "I'm not sure anyone has a truly self-improving company in every function"）。

## 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-12 | 初版：7 件一手素材归档（4 官方 transcript+1 自动字幕+1 官方 essay+1 MIT README）；跨源 12 条主张归纳；四学派合流表；诚实登记 |
| v1.1 | 2026-12-12 | 新增 `zh-cn/` 中文译本 7 件（AI 翻译＋抽查核验：金句中英对照/评测数字保真/自动字幕存疑标注）；引用纪律明确"〔材料〕以英文原文为准" |
| v1.2 | 2026-12-12 | zh-cn 译本按用户要求**改为中文文件名**（"讲者/项目-中文译题"式，映射表更新）；"no one knows… largely theoretical"误引核正（原话 very theoretical，出处 Paris 开场，batch talk 对应 caveat 另注） |