> 中文译本（AI 翻译，仅供内部学习参考）｜原文：reference/yc-ai-native/aiengineer-eBUyTS7SzV4-garry-tan-brain.md｜来源 URL：https://www.youtube.com/watch?v=eBUyTS7SzV4（官方 essay）｜翻译日期：2026-12-12

# 每家公司都应该有一个大脑（Brain）— Garry Tan，Y Combinator

Garry Tan，Y Combinator

AI Engineer World's Fair 2026（AI 工程师世界博览会 2026）

[Talk page（演讲页面）](https://ai.engineer/talks/eBUyTS7SzV4-every-company-should-have-brain) · [Video（视频）](https://www.youtube.com/watch?v=eBUyTS7SzV4)

## 每家公司都需要一个大脑

skills 把 agent 的工作组织起来，代码把运营状态保存下来，而一套经过策展的公司记忆，会把每一件完成的任务变成组织可以复用的能力。

### 我们现在该构建什么？

[0:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=15s)

当一个人就能完成过去需要一整个组织才能完成的工作时，你应该构建什么？Garry Tan 是以创始人、投资人和领导者的身份来面对这个问题的——他正在把 Y Combinator（下称 YC）这家二十年历史的机构改造成一家 AI 原生（AI-native）公司。他的野心是字面意义上的：一个人做出过去需要一千个人才能完成的工作。距离 startup battlefield（创业战场）只剩大约一小时，对在场听众来说，眼前的挑战是先认清"什么已经变得可能"，然后再决定要构建什么。

![演讲者双手合十，画面下方的字幕条标注 Garry Tan 为 Y Combinator 总裁兼 CEO。](https://ai.engineer/api/talk-essay-media/b3dbf61f5bbb87b5146e661b1c96c0edc134e8a4b1817e468aa78396d1428acf)

Garry Tan 在 AI Engineer World's Fair 的舞台上。

第一个例子是他自己的工程工作。2013 年，Tan 一边在为 YC 构建内部社交网络，一边投资各种公司。他回忆说，当时作为一名接近全职的工程师，他每天大约能产出 14 行可用的逻辑代码（不含注释）。他把这个数字与当下声称的每天 15–50 行、中位数接近 15 行的区间并列对照。如今他全职经营 YC，花在工程上的时间更少，还有下午 5 点接孩子的安排。Tan 报告自己的原始代码产出大约是当初的 400 倍；在对冗余代码和脚手架打了折之后，他声称下限是 8 倍、中位是 80 倍。这些都是个人估算；这场演讲既没有给出测量协议，也没有给出那些折扣背后的计算过程。

**他认为收益的来源在于工作被如何组织。** Tan 对比了使用完全相同的 **Claude** 权重、相同上下文窗口、相同 API，却分别拿到 2 倍与 100 倍提升的人。他报告称，YC Winter '25 批次中有四分之一的公司，其代码库有 95% 由 AI 生成，并称这一批是 YC 历史上增长最快、利润最高的一批。另外他说，YC 在种子轮投资的公司中已有 94 家营收突破 1 亿美元。他明确表示并未证明是 AI 生成的代码导致了这些增长。他给出的操作性区分在于：把 AI 当作自动补全来使用，还是把它组织成一支劳动力（workforce）。

### 一座用文件表达的组织

[4:11](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=251s)

一套 agent 系统已经具备可辨识的管理职能。一个 skill 文件把一种能力、一份工作描述得足够清楚，可以被执行。当 `CLAUDE.md` 变得太大时，一张 resolver table（解析表）可以把 agent 指向与当前任务相关的指令。Tan 举的例子是：当任务需要修改测试时，就加载 `tests.md`。系统不是把所有流程都塞进初始上下文，而是选择把哪一条流程带进这次工作。

| Agent 机制 | 组织职能 |
|---|---|
| Skill 文件 | 有明确岗位的员工 |
| Resolver table | 分派外来工作的组织架构图 |
| 归档规则 | 内部流程与合规 |
| 触发评估（trigger evaluation） | 对分派行为的绩效评估 |

分派决策本身也需要评估。一个"改测试"的请求，真的加载了预期的测试指令吗？Tan 把这称为绩效评估，因为把职责写下来并不够：系统必须证明自己确实在遵循它。他在分派示例里说的是 `tests.md`，在评估示例里说的是 `test.md`；实际实现需要由分派规则和它的检查共用同一个确切文件名。

下面这个小型 TypeScript 示例把那份契约写明了，并统一使用 `tests.md`：

```typescript
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

type TaskKind = "alter-test";

const instructionsFor: Record<TaskKind, string> = {
  "alter-test": "tests.md",
};

async function loadInstructions(
  task: TaskKind,
  load: (path: string) => Promise<string>,
): Promise<string> {
  return load(instructionsFor[task]);
}

async function checkTestRoute(): Promise<void> {
  const loaded: string[] = [];
  const text = await loadInstructions("alter-test", async (path) => {
    loaded.push(path);
    return "Test-editing instructions";
  });

  assert.deepEqual(loaded, ["tests.md"]);
  assert.equal(text, "Test-editing instructions");
}

async function main(): Promise<void> {
  await checkTestRoute();
  const instructions = await loadInstructions("alter-test", (path) =>
    readFile(path, "utf8"),
  );
  console.log(instructions);
}

main().catch((error: unknown) => {
  console.error(error);
  process.exitCode = 1;
});
```

这段代码检查的是任务已被归类为 `alter-test` 之后的加载行为；一次完整的触发评估还会检查 agent 能否识别出自然语言表达的改测试请求。因此这套组织机器可以绝大部分是 Markdown，只在需要显式契约或检查的地方使用代码。在 Tan 的框架里，通过 Claude Code 或 Codex 来工作，就变成了对那支劳动力进行招聘、培训和管理。

### 小团队，被维护的流程

[6:10](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=370s)

Tan 举了两家公司，作为他与这种结构相对应的经济性的例证：

| 公司 | Tan 报告的规模 | Tan 报告的团队人数 |
|---|---|---|
| Emergent | 公开上线后 8 个月内 ARR 达到九位数 | 在更早达到 1500 万美元 ARR 里程碑时只有 15 人 |
| Retell | 6000 万美元；演讲未说明该营收的统计周期 | 约 40 人 |

[Emergent](https://emergent.sh/careers) 被 Tan 归为 YC 的 Summer '24 批次，它自己的官网也报告了 1 亿美元 ARR 的里程碑。ARR 是年度化经常性收入的口径，不是已实现的年度营收。[Retell 自己的公告](https://www.linkedin.com/posts/retellai_retell-crossed-60m-arr-and-is-now-emerging-activity-7458171277539717120-3jx2) 把它的数字标为 6000 万美元 ARR，并给出 35 名员工；这是公司方面的另一份说法，并不能替代 Tan 给出的大约人数。至于他更宽泛的论断——这种人均营收水平在软件、石油和铁路史上都前所未有——仅凭这些例子本身并不成立。

组织机制是把销售、支持、运营和财务编码成由 agent 执行的书面流程。工程师负责维护那些 skills，并去做 skills 尚不能胜任的工作。Tan 甚至把报税列为可以用一个 skill 来表达的任务。于是编制问题从"每个职能要招多少人"，变成"哪些流程可以可靠地运行，以及在哪些地方仍然需要人介入"。

他描绘的画面是：YC 的批次教室里约 400 位创始人各自坐在笔记本电脑前，每天完成过去一个人一年的工作量。那是他的竞争性目标，而不是对这个房间的实测吞吐结果。工程之外的延伸则更具体：YC 的媒体、活动和财务人员正在创建 skill 文件和 cron 任务，其中包括从未打开过终端的人。Tan 说，一位财务同事用 YC 内部的 [OpenClaw](https://github.com/openclaw/openclaw) 和公司大脑，把大约 100 个 Excel 工作簿合并成了一个应用。她的角色变成了管理 agent，而不是先变成一名程序员。Tan 把他 400 倍的期望扩展到了整个组织。

### 把判断留在模型里，把状态存在代码里

[8:43](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=523s)

可靠的 agent 工作取决于判断计算应该发生在哪里。Tan 分出两个位置：

- **潜空间（latent space）：** 模型负责品味、判断，以及解读某人含糊地说出一句请求时到底想要什么。这些非确定性调用由 Markdown 指令来引导。
- **确定性空间（deterministic space）：** 普通软件执行明确的操作并维护状态。agent 可以用 TypeScript 或其他语言写下这些软件；Tan 还提到了 Erlang 和 Elixir。

按他的经验，反复出现的 bug 来源是把工作放在了这条边界的错误一侧。再好的指令，也无法替代"系统必须保持的状态"的显式表达。

Startup School 的座位安排让这条边界变得具体。Tan 描述了一个打算尝试的实验：涉及 6000 人的群体，每次安排 800 人就座，使每位参会者的邻座都是特别值得认识的人。模型可以判断人与人的匹配度，但座位的多维排布必须存在于它的上下文窗口之外。座位表是运营状态；理解两个人为什么应该见面则是判断。

一个被交给这项任务的人，可能会打印 800 页纸、把它们铺满一个房间，然后把人分组挪动。房间和纸张充当外部记忆，而人负责做匹配决策。软件版本需要同样的职责分工。Tan 推测，这项排座任务可能花掉几百美元的 token、大概十分钟，而不是一个月。这是一个提议中的实验，不是已完成的基准测试；他把它作为一个例子，说明他认为即便在大约六个月前还力所不及的工作，现在已有可能。

### 更大图书馆里摊开的三本书

[10:53](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=653s)

外部记忆早已是人类组织的核心。Tan 援引 George A. Miller 的 [The Magical Number Seven, Plus or Minus Two](https://cse.buffalo.edu/~rapaport/575/F01/miller56.html)（《神奇的数字 7，加减 2》），用七位电话号码和被忘记的第 8 件杂货来说明工作记忆的有限。Miller 的论文讨论的是随任务而变的限制、习得的组块（chunk）与再编码；它并没有确立一个普遍的"七位上限"，也没有解释电话号码长度的由来。有价值的组织学观察是：清单、组织架构图和档案柜，让人们得以协调那些装不进脑中的工作。

Tan 把一百万 token 的 agent 上下文比作大约 1000 页纸、或同时摊开的三本《哈利·波特》。他在向自己的孩子解释 GBrain 时描述道：agent 能在这些书里找到信息，并在几秒内跨三本书做出综合。页数和册数只是示意，也没有配套的针对具体模型的检索评估。他不把这当作 AGI 的证据；这只是一个不同的工作记忆档位，而我们熟悉的那些组织正是围绕旧档位发展出来的。

但即便是三本摊开的书，与一家公司的图书馆相比仍然很小。那座图书馆包含邮件、会议、决策及其背后的推理、客户对话和事故复盘（postmortem）。**上下文工程（context engineering）决定的是：针对当前任务，哪几本书是摊开的。** 大上下文窗口提供的是工作空间；它本身并不决定组织历史的哪些部分配得上这块空间。

### 图书馆需要一位管理员

[12:55](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=775s)

公司大脑就是图书馆加上图书馆管理员。检索增强生成（RAG）提供了一个原语，但把整个系统称作 RAG 会漏掉产品中很大一部分——就像把 Postgres 描述成 B 树，会漏掉外围整套数据库系统。更难的职责是：决定什么进入知识 wiki、如何对它做丰富和建链、把有用的材料提升到热记忆、把其他材料归档为冷参考，以及在事实互相冲突时做出裁决。

"值得被检索，才是产品本身（Being worth retrieving from is the product.）" Tan 把自己的实现命名为 [GBrain](https://github.com/garrytan/gbrain)，并把它描述为"agent 的 Postgres"：一个为任务挑选相关书籍的检索层。他说它可以配合任何 harness（运行框架）工作，而他特别喜欢 OpenClaw 和 [Hermes Agent](https://github.com/NousResearch/hermes-agent)。无论由哪个 harness 来干活，架构上的职责始终是上下文的选取。

Tan 报告说，他的个人 GBrain 库包含约 22 万页，主要由 agent 依据邮件、会议和二十年的笔记写成。当一位创始人就危机发来邮件时，他说自己的 agent 会检索与该创始人的既往对话、三家遇到类似问题的被投公司的案例，以及对他们有效的方法——而这一切发生在他读完那条消息之前。收益不只是找到一份文档，而是把相关经验带进当前的决策，让 agent 能基于 Tan 已经知道的知识来工作。正是那种共享上下文，让它更像一个同事，而不是一个助手。

### 记忆是生产基础设施

[14:27](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=867s)

公司大脑也会保存错误。没有策展，它就变成一个搜索能力极强的垃圾场：agent 会自信地检索出一条过时的事实，而一个糟糕的 skill 文件会不断复现一个糟糕的流程。更多的记忆解决不了这两种失效中的任何一种。

**记忆需要把"卫生"作为其运行模型的一部分。** Tan 指出三项职责：

- **来源（provenance）：** 保留每条事实的出处，使任何论断都可以被追溯。
- **矛盾检查（contradiction checks）：** 检测进来的信息与既有知识何时冲突，并解决冲突。
- **修剪（pruning）：** 给一位"人加 agent"的管理员明确的收藏维护职责。

把大脑当作生产基础设施，积累下来的知识才会随时间持续有用。把它当作倾倒场，得到的就是没人能够复盘重建的、极其自信的错误。

### 修正完之后，把流程沉淀下来

[15:13](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=913s)

与之配套的纪律是避免一次性的工作。agent 的第一次尝试可能令人失望，而让它修改结果只是开始。学习循环应当一直推进到被修正过的流程可以复用：

1. 在你选定的 harness 里给 agent 一个任务。
2. 检查它的输出，修正不满意的部分。
3. 结果好了之后，把这条已完成的工作流转成一个 skill。
4. 复用那个 skill，而不是把同一套流程再教一遍。

Tan 把沉淀这一步称为"skillify it（把它变成 skill）"，并把听众指向 X 上的一条帖子和一个 skill 文件，以便在他们自己的 harness 里完成这件事。他刻意设定的严苛标准是：如果同一件事你要问第二次，就说明第一次并没有把学习沉淀下来。

时机很关键：在输出令人满意之后再去沉淀流程，这样可复用的 skill 就包含了让工作变好的那些修正。做到这一点的组织，每天都在累积能力。做不到，那么无论模型质量多好，每一次新会话都可能从同样的组织失忆开始。用 Tan 的话说："模型质量是租来的（Model quality is rented）"；而从组织经验中建立起来的大脑，才是它拥有的东西。

### 构建公司，也构建它底下的记忆

[16:41](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1001s)

这就得到了一份具体的公司蓝图：精薄的团队、覆盖可重复工作的 skills、仍然待在代码里的创始人、一座公司图书馆，以及可以使用它的个人 AI。尽早开始沉淀知识，让图书馆在第一周就开始复利。GBrain 作为免费、MIT 许可证的选项提供，同时明确表示欢迎替代方案。目标是从一开始就围绕这些能力来塑造组织。

基础设施本身也是一个产品机会。公司大脑、个人上下文，以及挑选正确信息的那位管理员，都仍是有待开垦的领域。Tan 希望底层的记忆层能像 Linux 开放那样开放，而不是把 GBrain 本身做成他的商业生意。他邀请创始人围绕这一需求建立一家定义性的公司——并表示 YC 可能成为出资方。

采纳这套做法并不依赖于选择他的仓库。Tan 把 OpenClaw 比作法拉利，把 Codex 比作一台可靠的本田。他估计 Codex 能做到其中 90%，但并没有说明这个百分比背后的评估口径。可迁移的部分是：计算的放置位置、职责清晰的 skills、有管理员的图书馆，以及把已完成的工作沉淀下来的习惯。这些原则可以跨技术栈通行。

### 一座指向真正重要问题的图书馆

[18:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1095s)

结尾从公司设计转向对失业的恐惧。Tan 承认这种恐惧，接着论证：那些让团队能力成倍增长的创始人，能够展示一个更丰裕的替代方案。他的表述很直接："丰裕不是一份政策论文，而是发布出来的软件（Abundance is not a policy paper, it is shipped software.）"

他收尾的例子是一位父亲用一座研究图书馆去研究儿子的罕见癫痫病症。Tan 描述了一个为此研究整理出的、包含 80000 个 Markdown 文件的仓库。没有实验室，没有经费，这位父亲用一台笔记本电脑和一座图书馆去探索关于这种病症的已有知识的边界。这套架构与他描述公司时讲的是同一套：一座收藏、一位管理员，以及在需要的那一刻被带入上下文的相关材料。这段轶事讲的是研究的触达能力；它并没有确立任何治疗方案或医疗结果。

同样的模式扩大了"值得一试的项目"集合：那些看起来需要无法获得的专门知识的工作、bug 多到修不动的代码库、大到读不完的档案、难到清理不掉的数据集。Tan 把"不要试图煮沸海洋（boil the ocean）"的告诫，翻转成允许你去尝试更大问题的许可证；他把听众的飞行能力描述为机械意义上的，而非比喻意义上的。具体的挑战是同时构建 AI 原生的公司，以及它底下的那个大脑——让下一家公司更容易被建立起来的记忆与复利图书馆。他把这个挑战拉得很近——写下那个测试，发布那个 skill——然后回到战场上那些已经在尝试的公司，敦促听众去做其中做得最好的那一家。

## 关键要点

- 在结果令人满意之后把工作流转成 skill，就保住了让它成立的那些修正。下一次运行时，这些经验已经写进了它的指令里。
- 让模型判断谁和谁见面会有收益，让代码记录哪些座位已被占用。这样完整的座位表就不必进入模型的上下文窗口。
- 一座搜索能力极强的公司档案库，仍然可能把过时的事实喂给 agent。保留来源、消解矛盾、修剪旧材料，才能让检索到的信息更可信、让错误更容易被追溯。

## 资源

- [GBrain](https://github.com/garrytan/gbrain) — 开源的 agent 记忆系统，提供 markdown 知识存储、检索、可复用 skills、路由与评估工具。
- [OpenClaw](https://github.com/openclaw/openclaw) — 个人 AI 助手项目，有公开源码和安装说明。
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Nous Research 的 agent 项目，被点名为 GBrain 的一个 harness。
- [The Magical Number Seven, Plus or Minus Two](https://cse.buffalo.edu/~rapaport/575/F01/miller56.html) — George A. Miller 1956 年的论文，讨论信息加工、即时记忆、组块与再编码。

## 幻灯片

### AI Engineer World's Fair

Garry Tan 以敦促听众写一个测试、发布一个 skill 收尾。博览会的 logo 出现在活动网址上方。

[20:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1252s) [黑色背景上的 AI Engineer World's Fair logo，下方是活动网址。](https://assets.ai.engineer/sites/aiecode2025/sha256/0b73b32b55767f123e39df0d28a1b26703d6ceb4612640178814dfee6edf2e73.webp)

AI Engineer
世界博览会（World’s Fair）

HTTPS://AI.ENGINEER

## 完整转录稿

[0:00](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=0s) [欢快的音乐] 好，太好了。嘿，各位。

[0:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=15s) 大家都怎么样？[欢呼] 好。我们准备好迎接这场革命了吗？刚才 Theo 问的正是那个对的问题：我们现在该构建什么？

[0:27](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=27s) 我打算从桌子的另一头来回答它。呃，我是创始人，我是投资人，而我经营着一家有二十年历史的机构，它此时此刻正在变成 AI 原生的——对一家二十年的机构做这样一件事，是一件既奇怪又美妙的事。

[0:43](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=43s) 呃，我大概会花二十分钟讲讲，你知道，YC 是什么。我们在努力建立这样的公司：一个人做到过去要两-- 它-- 一个人做到过去要一千个人才做得到的事。我说这个不是比喻，我是说机--机械意义上，今年，这个房间里的各位将会

[1:07](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=67s) 做到这一点。大约一小时后，你们中的一些人就会走进 startup battlefield（创业战场），我希望你们走进去时清楚现在真正可能的是什么，因为现在可能的东西，比人们所相信的大得多、得多。

[1:25](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=85s) 所以让我先从一个数字说起，呃，你们知道，我因为这个在网上被撕得很惨，但不管怎样，我要在你们所有人面前再说一遍。

[1:32](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=92s) 呃，这是全世界唯一一个会去压力测试这个数字的房间，而我宁愿亲自跟你们一起做这个压力测试。2013 年，我是 YC 的合伙人，呃，在为 YC 构建那个内部社交网络，um，在、在 YC。

[1:44](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=104s) 呃，那时我也在投公司，但你们知道，我也算是一名接近全职的工程师。嗯，我做那件事的时候，一天大概能做到 14 行可用的逻辑代码。

[1:56](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=116s) 去掉注释，去掉所有废话，我写的就是这么多代码。如果你去看那个年代的文献，um，你知道，这其实是挺正常的水平。

[2:07](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=127s) 就是，有人写 15 行，有人写 50 行。它并不是——你知道的——我知道这个房间里很多人现在每天实际写的是成千上万行代码。

[2:16](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=136s) 嗯，那大概是中位数 15 行。那已经是当年我全力以赴的我。今年我全职经营，uh，YC。同一个人，同样的工时。奇怪的是，实际工时还少得多。

[2:28](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=148s) 呃，你知道，但我现在下午 5 点要去接孩子。我算了一下我的产出，大约是 400 倍。好了，在那儿第三排的怀疑论者替我把这个数字戳瘪之前，让我自己先来瘪它一下。

[2:41](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=161s) 如果你不信任原始代码量，那行。取你能忍受的、最病态的冗余罚，假定 agent 写的是臃肿的代码，假定一半是脚手架，假定我在给自己贴金。

[2:53](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=173s) 下限仍然是 8 倍，中间是 80 倍。这个数字无论你怎么折腾都是大的。而下面才是关键的部分，那个如果可以的话我想文在每个人眼皮内侧的部分。

[3:05](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=185s) 不是模型。拿到 2 倍的人和拿到 100 倍的人，用的是完全相同的 Claude，相同的权重、相同的上下文窗口、相同的 API。

[3:17](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=197s) 所以杠杆不在权重里，而在于你怎么把工作接线（wire the work）。而且不只是我。在 YC，我们天天看到这种事。在 Winter '25 批次里，四分之一的公司有这样的代码库，code bases 有 95% 由 AI 生成——而那已经是一年前了。

[3:32](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=212s) 那一批已经成为 YC 历史上增长最快、利润最高的一批。在 YC 历史上，总共已经有 94 家公司凭一张种子轮支票跨过了 1 亿美元营收。

[3:45](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=225s) 所以，呃，我想我们都知道这里在谈什么。我没法证明 AI 生成的代码导致了增长，但我能告诉你们的是：我们投的、增长最快的那些创始人，并没有把 AI 当作自动补全。

[3:58](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=238s) 他们把它当作一支劳动力。那些把工作接线方式做得不一样的公司，正是把曲线掰弯的公司。[咂嘴] 那么"把工作接线"到底意味着什么？没有幻灯片。

[4:11](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=251s) 这是整场演讲的核心，也是我最希望你们偷走的东西。我们在用 agent 构建东西这件事上学到的一切，都映射到一个组织上。

[4:21](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=261s) 没有幻灯片。

[4:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=263s) 没幻灯片，没幻灯片。

[4:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=263s) 抱歉，真的没有幻灯片。[笑] 我一张幻灯片都没有。太对不起了。[欢呼]

[4:31](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=271s) 一个 skill 文件就是一名员工。它有一种能力、一份工作，被写下来，清楚到有人能照着执行。呃，然后是 resolver table（解析表），uh，你们很多人，你知道，当你在用 Claude Code，它说 CLAUDE.md 里的上下文太大了，你就跑出去建了一张 resolver table。

[4:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=292s) 嗯，你知道，它——如果你不知道那是什么，它字面上就是：每当你需要，uh，修改一个测试时，就加载 tests.md，你会有一整张这样的东西。

[5:02](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=302s) 嗯，那就是一张组织架构图。一个任务进来，resolver 决定由谁处理、它去哪里。呃，归档规则就是你的内部流程。所以它可以是，um，你知道的，resolver 到底有没有在起作用，uh，是不是，你知道，是不是真的合规，呃，还有 trigger evals（触发评估）。

[5:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=323s) 于是你走进去，真的写一个测试来说："当我需要修改一个测试文件时，test.md 到底有没有被加载？"那些就是绩效评估。所以，你知道，我们做了什么？

[5:36](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=336s) 就是字面意义上，组织的每一个部分——那个你过去必须招一千个人才能拥有的组织——我刚刚已经告诉你们那些东西是什么了。它们是 markdown 文件，还有其他类型的 markdown 文件，里面也许还有些 TypeScript。

[5:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=352s) 我们一直都在构建组织，只是我们没有一层管理（management layer）。但现在我们有了。当你坐下来用 Claude Code 或 Codex 时，你不是在写软件，你是在招聘、培训和管理一支由 markdown 组成的劳动力（a workforce made of markdown）。

[6:10](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=370s) 呃，你知道，就是——YC 里有大量公司正在这么做。呃，Emergent，一家 Summer '24 出来的 AI 应用构建工具，他们从公开上线到 ARR 达到九位数用了 8 个月。

[6:22](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=382s) 呃，他们跨过 1500 万美元 ARR 的时候，uh，只有 15 个人。Winter '24 的 Retell，现在 6000 万美元，大约 40 人。那种——那种人均营收以前是不存在的，不在软件里，不在石油里，不在铁路里，从来没有。

[6:38](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=398s) 这些不是自然的怪胎。它们只是第一批原生地建立在新物理学之上的公司。那么这样的公司究竟是怎么运转的？不是靠给销售、支持、运营和财务招几百个人。

[6:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=412s) 我在 YC 内部看到的那些 AI 原生公司，把所有这些都编码成 skills——由它们的 agent 执行的书面流程——然后他们招，他们招工程师，工程师的职责是维护那些 skills，并去做 skills 目前还做不了的工作。

[7:07](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=427s) 这就是一家 AI 原生公司，而且它不是思想实验。如果你有一个对应的 skill 文件，它就真的会替你把税报了。现在，想象一下 YC 的 [REDACTED:location]。它实际上挺像这样的。

[7:20](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=440s) 嗯，400 家公司或者 400 位创始人坐在长桌旁，呃，你知道，我能想象你们每一个人，每天一人一台笔记本电脑。你们在一天之内做完，uh，过去一个人整整一年的工作量。

[7:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=455s) 那不是未来。那实际上就是此刻的及格线，如果你没做到，你的竞争对手做到了，而他们会礼貌地吃掉你的午餐，并且为此感谢你。

[7:43](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=463s) 这里有一个大多数工程演讲都会漏掉的延伸，uh。不只是工程师。嗯，在 YC，uh，随着我们完成自己的转型，是我们的媒体人员、我们的活动执行、我们的财务团队。

[7:54](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=474s) 一些一辈子没打开过终端的人正在建 skill 文件和 cron 任务，而，uh，我们财务的一位同事刚刚把大约 100 个 Excel 工作簿塌缩成一个应用，是她用 uh，我们内部的 OpenClaw 和公司大脑做出来的。

[8:11](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=491s) 她不是程序员。她现在是一名 agent 的管理者，而现在 YC 的每个人都是。

[8:17](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=497s) 所以这就是为什么 YC 能以它现在的规模运转，而我们的员工数放在任何其他同规模的公司看来都像是一个四舍五入误差。这不是因为我们工作更拼命，而是因为我们有一种不同类型的组织，这就是全部——这就是整场游戏。

[8:29](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=509s) 不只是 400 倍的工程师，而是一家整体运行在 400 倍于其他所有人水准上的公司。所以，你知道，如果关于这一点你只记得一件事，uh，我的意思是，这也是我一路不得不自己发现的事情之一。

[8:43](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=523s) 就是你实际上必须非常、非常小心那些算力——计算究竟发生在哪里。呃，它几乎总是发生在两个不同的地方，而我们遇到的所有 bug、所有成问题的 AI 工程，通常都是因为，uh，等式这一侧的某个东西本该在

[9:02](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=542s) 另一侧。呃，我会说的第一个区域是 latent space（潜空间），也就是 LLM 本身。它是，你知道，你用它来做什么？品味、判断，以及在人类含糊地说出某句话时理解他到底想要什么。

[9:14](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=554s) 那些非确定性的调用，那些活在模型里的计算，你用 markdown 文件来引导它。呃，然后 deterministic space（确定性空间）是 uh，工程师们熟悉的东西。比如你的、你的代码 agent 跑去写 TypeScript，或者，你知道，也许它们在写，um，你知道，如果你用 Elixir 的话就是 Erlang。

[9:33](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=573s) 嗯—

[9:34](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=574s) 哇哦。

[9:34](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=574s) 对。确定性空间是第二个位置。嗯，这么说吧，你知道，这是我们接下来的 Startup School 上遇到的一个真实问题。我们有 6000 人，或者，uh，我们打算试着……

[9:44](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=584s) 你知道，我们打算做的实验之一是：能不能一次安排 800 人就座，um，完美地聚簇，让你左边和右边坐的人，正好是你在 Startup School 上最该认识的那个人。

[9:56](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=596s) 嗯，我们必须把这件事做在确定性空间里，并结合潜空间。呃，这个计算，这个计算，这种"每个人究竟在一个 um，你知道的，由 800 个座位组成的多维数组里的哪个位置"的实际存储，um，它其实是不能活在上下文窗口里的。

[10:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=615s) LLM 要去做那部分属于人的工作，把人安排入座。嗯，如果一个 um，你知道，一个真人被交付了这件事，他要做的其实正是这样。

[10:25](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=625s) 你大概得真的打印出 800 页纸，走进一个大房间，然后，就像，说："那这个人放哪儿？"只是现在这一切可以，um，在你的电脑里发生。它可以——不用花掉一个月，也许能——你也许能用，uh，你

[10:39](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=639s) 知道，价值几百美元的 token，大概十分钟就做到。嗯，所以那，你知道——我会说这是相当了不起的。这些事情甚至，uh，我不知道，六个月前你还做不到。

[10:53](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=653s) 嗯，这就把我带到了工作记忆，而，uh，你知道，算是我理解它最喜欢的方式是，um，你和我，人类，我们一次脑子里只能装下大约七件事。

[11:05](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=665s) 呃，"Seven Plus or Minus Two"（7 加减 2），它是认知心理学最著名的论文之一，而它正是为什么，uh，本地电话号码是七位数字，以及为什么你会忘记购物清单上的第 8 样东西。

[11:18](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=678s) 呃，那基本上就是一个人的全部工作记忆，而人类建立过的每一个制度，每一份清单，每一张组织架构图，每一个档案柜，都是为那个限制装的假肢——想想还挺狂野的一件事。

[11:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=695s) 但一个 AI agent 能装下 100 万 token。那大概是 1000 页。最近我在试着向我的 [REDACTED:age] 解释 GBrain 是什么。我说，"就是，你知道的，这个 AI agent 可以让大约三本《哈利·波特》同时在脑子里摊开着，而且它能在其中任何一本里找到一根针，并且跨着

[11:55](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=715s) 三本在几秒钟之内把它们综合起来"，实际上这挺有魔力的。三本《哈利·波特》对比七位数字。

[12:05](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=725s) 我是说，这挺惊人的。我是说，我不知道。这算 AGI 吗？也许不算，但它已经是一个非常不同的运行档位。地球上几乎每一家公司仍然在运行一个为"七位数字大脑"设计出来的组织。

[12:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=743s) 但注意这同时还告诉你什么。三本书是很多，但也非常少。你的公司不是三本书。每— 你的公司是一座图书馆。每一封邮件，每一次会议，每一个决策、它的推理，每一次客户对话，每一次事故复盘。

[12:39](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=759s) 决定你的 agent 是天才还是金鱼的那个问题是：谁来决定那张书桌上摊开的是哪三本书？那就是上下文工程，而这就是公司大脑是什么。

[12:55](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=775s) 它是图书馆加上图书馆管理员。现在，你们有些人已经在想："这不就是 RAG 嘛。"你说检索是原语，这没错，就像 Postgres 也不过是 B 树。

[13:06](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=786s) 难的是它周围的一切。一开始什么东西会被写进知识 wiki，它如何被丰富、被建立链接，什么被提升为热记忆、什么被归档成冷参考，两个事实不一致时谁来裁决。

[13:21](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=801s) 检索是容易的。值得被检索才是产品（Being worth retrieving from is the product）。所以我一直在公开地构建我自己的那一个。它叫 GBrain。它跟任何 harness 都能配合，但它最喜欢 OpenClaw 和 Hermes Agent。

[13:33](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=813s) 它实际上是 agent 的 Postgres，一个检索层，它的工作是弄清楚，uh，对任何 thri— 你知道，对任何任务，应该把哪三本书加载进 agent 的脑子。

[13:44](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=824s) 我的个人那一个开始的时候大概是满满一屋子的书。现在它是一个仓库，大约 22 万页，主要由我的 agent 从我的邮件、会议、二十年的笔记，uh，还有我活出来的经验里写成的，而这就是重点。

[13:59](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=839s) 它是我的第二大脑，当一个创始人为一场危机给我发邮件时，在我开始读这— 在我甚至还没读完那封邮件之前，我的 agent 已经调出了与那位创始人的全部既往对话、三家被投公司——它们撞过同一堵墙——以及对那些人真正有效的做法。

[14:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=855s) 呃，当我的 agent 做任何事时，它做的、它做的每一件事都知道我已经知道的东西，那就是助手和同事的区别。所以让我压力测试一下我自己的说辞，因为不管怎样你们也会这么做的。

[14:27](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=867s) 公司大脑确实有失败模式。呃，一个没人策展的大脑会变成一个搜索能力很强的垃圾场。检索会带着十足的自信把一条过时事实翻上来。um，一个糟糕的 skill 文件会把一个糟糕的流程永远编码下去。

[14:46](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=886s) 呃，这很糟。所以那个原语— 原语不是记忆。是记忆加卫生：每条事实上的来源（provenance），矛盾，当新信息与旧信息相撞时的矛盾检查，还有一位管理员，人加 agent，他的实际工作就是修剪。

[15:03](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=903s) 把大脑当作生产基础设施，它就会复利。把它当作倾倒场，你就会得到一个非常自信、错在没人能追溯的方式上的 agent。

[15:13](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=913s) 还有，um，我认为这条纪律，你知道，就我个人而言，uh，是让它— 让我们的公司大脑和我的个人 AI 产生复利的东西。um，那是我的招牌动作，uh，你知道，我会对每一家 YC 公司、对每一个 uh，YC 内部的人说同一句话：绝不要做一次性的工作（never do one-off work）。

[15:31](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=931s) 你可以打开 OpenClaw，你可以打开你的 harness，你派一些活，然后当你满— 你知道的，它会交回来。它，你知道，干得挺差的。

[15:38](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=938s) 有点像一名不太行的实习生。但好处是你可以直接说："嘿，我不喜欢那个。修一下。"对吧？我确信你们所有人都这么干。

[15:46](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=946s) 但不要停在那里。你实际上需要在，在那个任务结束时，uh，把它 skillify（变成 skill）。我在 X 上有一篇关于这个的博文。你可以搜 skillify it，你知道的，去拿到那个 skill 文件，然后把它加载进你、你自己的 harness，它就会把你刚才做的一切

[16:05](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=965s) 变成一个你可以复用的 skill。因为如果一件事你要问第二次，你就失败了。um，所以是的，如果你只记住一件事，那就是这个。就像当 y— 你知道的，用你的 AI agent，做完之后如果你对输出满意，就把它 skillify。

[16:22](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=982s) 它会非常棒。um，一个像这样把自己学到的东西沉淀下来的组织，每一天都变得更聪明。不这么做的组织，每天早上醒来都带着失忆，无论模型有多好。

[16:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=995s) 模型质量是租来的（Model quality is rented），但如果你建立了你的大脑，你、你就拥有那个大脑。

[16:41](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1001s) 所以正面回答 Theo 的问题：我们现在该构建什么？构建 AI 原生的公司，而不是一家只是在使用 AI 的公司。一家从第一天起就长成我刚才描述的那种形状的公司。

[16:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1012s) 一个精薄的团队。每件事都有 skill 文件。创始人仍然在代码里。图书馆。这座图书馆，这个公司大脑，你的个人 AI。uh，你愿意的话可以用 GBrain。uh，它是开源而且免费的，但你不必用它。

[17:04](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1024s) 有很多非常好的替代品。这、这座图书馆会从第一周就开始复利，而你整个组织会被接线成大约 400 倍的运行方式。

[17:16](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1036s) 如果你想要那片全新的绿地，如果我 [REDACTED:age] 并且坐在你坐的位置上我会构建的那个东西：地球上的每家公司都即将需要一个大脑。

[17:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1043s) 一个意味着你再也不用重新问那些你已经知道的事情的记忆层。一个真正了解你的个人 AI。我们正在以公开、MIT 开源的方式构建 GBrain。

[17:32](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1052s) 嗯，我并不想靠这个赚钱，因为我认为这一层应该像 Linux 开放那样开放。但这一层本身，公司大脑、个人上下文、挑那三本书的管理员，全都是完全敞开的领地。

[17:45](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1065s) 我希望有人能在这里建立起那家定义性的公司，而如果有人做到了，我希望 YC 能投你。现在让我用一种也许会拆自己台的方式诚实一下。

[17:56](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1076s) 你并不需要我的工具才能开始。OpenClaw 是法拉利。我会一直推荐它，但 Codex 是一台很好的本田。它能做到其中 90%。

[18:06](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1086s) 呃，它不会把你脸都炸掉，但它会把你送到那里。用什么都行。概念才是重点，不是我的仓库。你知道，想想计算应该发生在哪里。

[18:15](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1095s) 把 skill 文件当员工用。图书馆和管理员。绝不做一次性的工作。这些会跟着你走到任何技术栈。那么让我把这场落地。现在世界上很多人非常恐惧所有这些工作会怎么样，我理解这种恐惧，但我想直白地说，那是一种

[18:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1115s) 想象力的失败，而这个房间里的各位就是它的答案。我刚才描述的那些，你会把它带回你的创业公司。你会让自己成倍放大，你公司里的每个人都会让自己成倍放大，然后你们会去建立那些成为灯塔的公司，

[18:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1132s) 成为这一切在社会中究竟如何运转的灯塔。丰裕不是一份政策论文，而是发布出来的软件（Abundance is not a policy paper, it is shipped software）。我有一位朋友患有某种罕见的癫痫。他建了一个 80000 个 markdown 文件的仓库，一座为一个小小的 [REDACTED:gender] 准备的公司大脑，他把自己推到了人类— 关于他儿子的

[19:14](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1154s) 确切病症，人类所知的一切的绝对边缘。没有实验室，没有经费，没有许可。一位父亲，一台笔记本电脑，一座图书馆。那不是一段花絮。那正是我过去 20 分钟一直在描述的那套架构。

[19:28](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1168s) 一座图书馆，一位 l— 图书馆管理员，正确的三本书在正确的时刻摊开，指向这个 [REDACTED:gender] 在这个世界上最爱的东西。你现在就能做到这件事。

[19:38](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1178s) 每一个你曾想过"我真希望有那个人，可我弄不到他"的问题，你都能有了。每一个你觉得 bug 多到修不动的代码库，你全部都能修。

[19:49](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1189s) 每一份大到读不完的档案，每一个乱到清理不掉的数据集，每一片被告知不要去煮沸的海洋，我们现在可以煮沸海洋了。[观众鼓掌]

[20:11](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1211s) 而你们每一位都能飞，不是比喻意义上的，是机械意义上的，而且你必须如此——为了生存，为了繁盛，为了赢。Theo 问我们现在应该构建什么，这就是完— 完整的答案。

[20:26](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1226s) 建立那家 AI 原生的公司，并且建立它底下的那个东西，大脑、记忆、那座复利图书馆。它让你之后的每一家公司都更容易被建立。去煮沸海洋。

[20:39](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1239s) 去写下那个测试。去发布那个 skill。

[20:42](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1242s) 你们马上要在战场上看到的一些公司已经在这么做了。去建立那家做得最好的。谢谢。[观众鼓掌] [欢快的音乐]
