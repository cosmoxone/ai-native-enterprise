# 《AI Native 转型落地指南》提纲 v1.4

> 文档版本：v1.4 | 日期：2026-12-12 | 状态：提纲 v1.4＋**全章稿 v1.0 已出**（[44](44-AI-Native转型落地指南.md)，18 章全部完成）；大白话版提纲 [45](45-AI-Native转型落地指南-大白话版提纲.md)
> 读者：**中小型公司（10–200 人）与创业公司的创始人 / 业务负责人 / 新业务操盘手**（甲方自驱视角，无 FDE 驻场）
> 素材基线：`reference/yc-ai-native/`（7 件 YC 一手）＋ `reference/ai-native/`（14 件方法论）＋ `reference/agent-patterns/`（12 件资产）＋ `reference/domain-roadmaps/`（3 件补充：O'Reilly 六层栈／StrongDM×SimonWillison／Dashly 营销 11 案例）＋ 远海案例 21 件产物＋ `skills/fde5`、`skills/ai-native-poc`
> 关联：[40-调研](40-AI-Native业务流程重构方法论与资源调研.md)｜[43-YC综述](43-YC-AI-Native公司方法论综述.md)｜[45-大白话版提纲](45-AI-Native转型落地指南-大白话版提纲.md)｜[yc-ai-native/README](../reference/yc-ai-native/README.md)

---

## 0. 定位与差异化

**一句话定位**：YC 告诉你 AI-native 公司应该长什么样；本指南告诉你**一家已有业务的小公司如何一步一步长过去，且每一步可验收**。

| 输入 | 贡献 | 本指南取其 |
|---|---|---|
| YC（Diana Hu / Blomfield / Garry Tan / Warren） | 公司=递归自改进闭环+公司大脑+边缘的人；组织即文件；服务公司经济账 | 目标态形态、loop 五层、legible、IC+DRI、variance/COGS/定价 |
| Anthropic / OpenAI 正典 | workflow vs agent 判据、五模式、guardrails 七类、上下文工程、多 agent 经济学 | 编排/护栏/多 agent 工程语法 |
| Eraneos / multiplierai / unite.ai | outcome-backward、13 积木、维度压缩、handoff | 流程重设计操作法 |
| O'Reilly 六层栈 / StrongDM / gstack / Dashly | 基础设施分层、software factory 阶梯、eval-and-delete、营销案例 | 第 8/12/16/17 章证据 |
| 本项目交付实践（远海+两 skill） | 断言先行、档位制 S0–S3、PoC 链、四层核验、单据即契约 | **存量转型路径与验证纪律（YC 不覆盖的空位）** |

**体例专利**：每章＝**判据**＋**工具**（表/模板/命令）＋**红线**＋案例（三态标注）。
**诚实纪律**：外部数字三态标注（材料/厂商/推断/待测）；YC 讲者倍数不充当基线；mock 不进成绩单。
**书名候选**：《一单一案：中小企业 AI Native 转型落地指南》／《把公司重造一遍：AI Native 转型 90 天》

---

## 1. 全书结构（八部 18 章＋附录；✅=已写，**18 章全部完成于 44 号 v1.0**）

### 第一部｜认知与定位
- **1 AI Native 公司是什么、不是什么** ✅：四范式梯度表（远海对应列）；开环vs闭环（Diana 控制论原话）；AI=OS 不是工具；目标态一句话（闭环+大脑+边缘的人）；反定义清单（copilot 加满/买工具/自动化/无人化四≠）；五学派一张图；三问自测；案例（远海双轴/Chesky〔厂商〕/Emergent〔估计〕）。红线：copilot 加满≠native。
- **2 你在哪一格：自评与选路** ✅：L0–L4 自评表（按证据打分）；Blomfield 之问原话（"would you start it in this shape… no excuse"）；新建vs存量两条路；存量三选项表（逐段置换/skunkworks Mutiny/绞杀者）；选路决策树；远海三阶段案例（目标态设计不改当前执行节奏）。

### 第二部｜选点与经济
- **3 从一条单据、一个闭环开始** ✅：五问判据+unite 十特征+Warren 市场四特征+Sam Altman test；红线场景清单；反选；选点打分表；远海/Tranio 案例。
- **4 先算账：AI 运营杠杆与方差** ✅：COGS 三件套各设 owner；variance=生存风险（抽检操作化）；throughput/cycle time 是产品指标；定价四式（禁 cost-plus/undercut）；early demand trap；build>buy；honesty check；单件经济账模板；成本锚（$1000 vs $200）；token 禁 KPI。

### 第三部｜重设计
- **5 把流程拆了重装** ✅：outcome-backward 五步（远海 07 完整走查：Outcome 句式/度量表/WF-1~6 浪费清单/D1~6 删并单源/T1~15 积木序列/E4 变更回环）；13 积木+频次启发式；维度压缩（70→12 案例）+回潮监测；北极星句式+TIPOO。工具：浪费清单+积木清单+handoff 基线表。红线：先自动化后简化；判断点当浪费；纸面 SOP 当现状。
- **6 人机边界与护栏** ✅：三条分界同构表（deterministic/judgment＝latent/deterministic＝workflow/agent）＋误置失败例；J 点四维打分法+远海 J1~4；workflow vs agent+五模式选择表+先单 agent 基线；gate=系统级零容忍（违反 blocked 不进人工）vs J=判断；quality gate 优先对抗模型；护栏七类→中小配置表+tool-call 层放置；留痕六字段+drift 复查。工具：J 登记表+gate 配置表+护栏 checklist+留痕 schema。
- **7 把公司写成文件** ✅：组织即文件四映射表；"managing a workforce made of markdown"＋一人公司即组织；SOP→Skill 五要素映射表（superpowers writing-skills）；fat skills thin harness；skillify-after-correction（让它做错→纠正→全写进去）＋"bad skill encodes bad process forever"→eval-and-delete；trigger evaluation（路由绩效考核＋tests.md/test.md 文件名精确匹配坑＋分类/加载两段测）；入库门禁（断言+路由用例+归属）。工具：职责页+skill 模板+resolver 表+评测清单。

### 第四部｜基础设施与使用【v1.1 新增】
- **8 AI Native 基础设施怎么建（含多 Agent 协同）** ✅：O'Reilly 六层+三共性自查；中小最小基础设施表（L3/L5/L6 优先、L4 薄）；多 agent 何时用（广度优先/高价值/超 context；15× token 经济学）/怎么协同（orchestrator-workers+superpowers 交接协议+ledger rulings）/可靠性（checkpoint/trace/rainbow/先同步）；评估小样本+LLM-judge+人工；YC 夜间监控 loop=最该先建的多 agent 形态。红线：单 agent 未过断言禁多 agent；guard 在 tool-call 层。
- **9 团队与个人怎么用这套基础设施** ✅：个人五步（今晚/周末/skillify/来源/librarian）；团队 legible 公约（录一切/禁 DM/artifact/on-demand dashboard）＋**隐私红线（告知同意/最小化/权限分级，YC 未覆盖）**；adoption ladder L0–L4；组织即文件日常操作＋非工程岗入口（财务 Excel 案例）；会议替代（Chesky）；预算与 DRI 问责；换壳不换语言沟通口径。工具：团队使用公约模板。

### 第五部｜闭环与验证
- **10 让公司可查询：记录一切＋记忆卫生** ✅：legible 判据三问；记录四对象清单（会议/沟通/动作/软件）＋diarize→breadcrumbs；活手册案例（YC 2000h→150 页月更，并入或丢弃＝learning loop）；记忆卫生三责（provenance/矛盾检查不静默覆盖/pruning＋hot/cold）＋"检索好≠记忆好"；确定性侧卫生（远海 D1/D4＋原子字段 recalc）；一个书架起步（GBrain 22 万页/癫痫父亲 8 万页）。工具：library 目录公约+页头模板+活手册再生骨架+librarian 周清单+记忆卫生卡。红线：dumping ground；记录不配同意＝监控；原始转写塞 context；矛盾静默覆盖。
- **11 自改进 loop 的五层架构** ✅：agent=sidekick vs loop=睡觉时变好；开环 vs 闭环；五层语法表（sensor/policy/tool/gate/learning×远海映射）；YC 夜间监控 loop 走查（失败查询→根因→MR→次日成功；**中小默认人审门禁**；监控者不替执行者干活）；hill-climbing 三件套（可度量 outcome/想法-测试/keep-discard）＋山是人定的＋平台期人换山；loop 覆盖率定义与防虚标（开环不计）；北极星四数仪表盘；前置闸门顺序；Blomfield 诚实声明。工具：loop 设计卡+夜间验收晨间五问+覆盖率盘点表+三件套卡。红线：未审合入＝夜间雪崩；没有山＝空转烧 token；覆盖率虚荣。
- **12 断言先行与四层核验** ✅：20 条断言三分类+内置坏例；同编号纪律；四层核验（含数字复算）；mock 不进成绩单/阶段定位；eval-and-delete（gstack）；holdout 隔离（StrongDM）。工具：断言模板+runner 规格。

### 第六部｜组织与演进
- **13 组织重排：IC＋DRI，人在边缘** ✅：去 human middleware 前提（queryable+artifact-rich，不是裁员许可证）；Dorsey 三角色→Blomfield 两角色（删第三原话）＋禁委员会；AI-founder=创始人本人义务（conviction 不可外包原话）；保留区清单（谈判 20 年/联创分手例）＋honesty check；四新职责可兼任但写名字（librarian/eval officer/gate owner/loop DRI）〔推断〕；token 禁 KPI（leaderboard 必被 game 原话）；**skills 所有权政策（Maya 两版本）**；沟通口径配真实决策权与利益安排（X-11 过程数据不考核个人）。工具：决策权矩阵+四职任命+保留区清单+话术卡。
- **14 档位制与非均衡演进** ✅：S0–S3 定义表（远海 12 原文）＋核心纪律（藏宣称不藏能力/验证；登记制；决策层全程知情；快车道不免验）；老系统四处置表（启用复用/集成对接/旁挂新建/替换重建）＋绞杀者按模块不做整系统＋HERP 集成主轴；集成时序三态（旁路→半主循环→主循环）＋旁路数据不进飞轮；handoff 阶梯（10–11→≤5→≤3 建议值）；远海映射案例（handoff≤3 终局 S3 不主动讲）。工具：档位映射+四处置判定+S3 登记+handoff 阶梯表。红线：一把梭；S3 提前官宣。
- **15 90 天节奏与复利** ✅：2 周见效 90 天定型；Garry 90 天曲线原话（week1 toy/week4 flywheel/week12 别人想借=startup；"Flat, flat, flat, then not"＋第 2 周弃坑高发）；12 周周级表（过闸判据+资产增量列）；资产四件（书架/说明书/考题/数据）＋软件可丢弃 context 珍贵；第二单更快=复利检验；招人/外包/买工具/token 预算四判据表。工具：90 天工作簿周页+周会议程 30 分钟。

### 第七部｜领域行动路线图【v1.1 新增】
- **16 营销领域行动路线图与参考案例** ✅：营销单据观；红线（对外发送人工终审/PII/variance=品牌信任）；11 案例表〔厂商口径〕+深读三例（Tranio 多 agent/Unilever 内容线/Sephora 决策ing=维度压缩）；90 天五阶段（P0 数据就绪→P4 限量试点）+断言闸门；营销 loop 五层卡。红线：自主投放无 guard；跳 P0；厂商百分比当承诺。
- **17 研发领域行动路线图与参考案例** ✅：adoption 阶梯 R0–R3（中小默认 R1–R2）；案例（StrongDM DTU/holdout/satisfaction/attractor 无代码 repo；gstack 对拍；YC W25 95%〔估计〕；PostHog/YC 自改进 loop；Karpathy 并行纪律）；90 天路线图（spec+断言→holdout→子 agent 协议→夜间 loop 人审→技能资产）；gate 与隔离清单。红线：安全关键进 R3；tests 作弊通道；强依赖多 agent；$1000 照抄；未审合入。

### 第八部｜风险
- **18 十三种死法与诚实声明** ✅：验尸表（死法/早期症状/解药章三列，13 行各注出处）；premortem 卡（最多选 3＋预警指标＋阈值＋动作＋DRI）；七条诚实声明（YC 倍数全估计/自改进是设计图/厂商数字待验证/本书基线全占位/SMB 实证缺/合规待法务/mock 不进成绩单）；收尾定位句+今晚三件事。

### 附录
- A 模板包 14 件（v1.0 已随章携带 17 件最小版：T2–T18 除 T1；独立分发版待出）
- B 最小 PoC 六步路径（ai-native-poc 五原型清单）
- C 素材索引与阅读顺序（YC7＋ai-native14＋agent-patterns12＋domain-roadmaps3＋远海21）
- D 术语表（legible/queryable、闭环、handoff、维度压缩、DRI、skillify、variance、AI operating leverage、holdout、satisfaction、DTU、rainbow deploy…）

---

## 2. 配套产物形态

1. 文档册（18 章，每章 3–6 千字＋三件套）；2. 模板包 14 件独立分发；3. 可执行附件 fde5＋ai-native-poc 两 skill（读者跑完自己那张单据）；4. 脱敏 PoC 包（远海六原型通用单据版）；5. `content/` 专栏切分（每章一篇＋15 分钟可复现）。

## 3. 其他落地建议（执行顺序）

1. **样章先行** ✅ **已完成全章稿 v1.0（18 章全部）**；下一步：读者反馈迭代＋附录 A–D（独立模板包/PoC 六步/素材索引/术语表）。**大白话版提纲 ✅ 已出（45 号）**：18 章逐章"解决什么问题/你要做的/做错了会怎样"＋读前小词典。
2. **dogfood 补实证**：W6 结构自测 ✅ 已完成（`output/fde5/w6_selftest_20261212/`：远海回填实例＋覆盖矩阵＋G1–G5 发现处置）；真实公司 dogfood 执行方案已就绪（intake 六项＋90 天排期＋回填目标），**待用户提供 1–2 家真实 10–80 人公司**（现仅远海一个中大案例）。
3. **W6 方法包同源** ✅ 已建：`prototype/fde5/prompts/w6_ai_native_process.md`（outcome-backward 五步＋13 积木＋J 点四维＋gate＋loop 五层卡＋20 条断言种子，与第 5/6/11/12 章共用）；已接入 fde5 skill（可选扩展步）与 ai-native-poc skill（06 产物直接作 S3/S6 输入，编号沿用不重编）。
4. **北极星仪表盘**：handoff≤N＋loop 覆盖率＋夜间提案采纳率＋variance 四数。
5. **YC 主张验证对照表** ✅ 已入 43 号 §8；指南引用连带披露。
6. **版权与引用**：YC transcript 注明 URL/日期；gstack MIT；O'Reilly/Dashly/StrongDM 注明出处与厂商口径；沿用"吸收方法论不搬代码"。
7. **发布节奏**：样章→模板包→skill 更新→全册→专栏；每阶段过"读者能否照做并复算"门禁。
8. **v1.1 新增章节的材料缺口已补**：多 agent 基础设施（O'Reilly 六层＋Anthropic 多 agent 经济学＋superpowers 协议）、营销案例（Dashly 11 件）、研发案例（StrongDM×SimonWillison＋gstack）；仍缺：SMB 实证、成本实测、合规细则（第 9 章隐私红线为推断，需法务复核）。

## 4. 变更记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-12 | 初版：四学派合流；五部 14 章；配套形态与 7 条落地建议 |
| v1.1 | 2026-12-12 | 扩为八部 18 章：新增第四部（8 基础设施含多 Agent／9 团队与个人使用）与第七部（16 营销／17 研发路线图+案例）；章号重排；样章稿 44-v0.1 携带 7 章；补 domain-roadmaps 3 件素材；隐私/成本/隔离红线入章 |
| v1.2 | 2026-12-12 | review 后修订：44 升 v0.2（9 章已写，含 5/6）；5/6 章要点细化（远海 WF/D/T/J 编号体系、gate vs J、护栏配置表）；死法章定名十三种；skills 所有权政策入 9/13 章要点 |
| v1.3 | 2026-12-12 | 44 升 v0.3（11 章已写）：**10/11 章 ✅ 并细化要点**（记忆卫生三责/活手册/loop 五层×远海映射/夜间 loop 人审门禁/hill-climbing/覆盖率防虚标）；附录 A 最小模板 7→11 件；**W6 方法包已建并接入两 skill**；W6 远海结构自测完成（G1–G5）；真实公司 dogfood 方案就绪待排期；**大白话版提纲独立成 45 号文档**并互链 |
| v1.4 | 2026-12-12 | **44 升 v1.0 全章稿（18 章全部完成）**：1/2/7/13/14/15/18 章 ✅ 并细化要点（四范式+五学派图/L0–L4+Blomfield 之问+决策树/四映射+SOP→Skill+trigger eval 文件名坑/两角色+四新职责+所有权+真实安排/S0–S3+四处置+时序三态/90 天周级表+资产四件/验尸表+premortem+七条诚实声明）；随章最小模板 11→17 件；下一步=附录 A–D＋读者反馈＋dogfood |