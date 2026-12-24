> 中文译本（AI 翻译，仅供内部学习参考）｜原文：reference/yc-ai-native/garrytan-gstack-README.md｜仓库：https://github.com/garrytan/gstack（MIT License）｜翻译日期：2026-12-12

# gstack

**gstack：交付你敢信任的、由 agent 写的代码。** 能抓出致命 bug 的 review，能拦下破坏性命令的守卫，以及一份自带证据的 PR。gstack 公开地拿它自己去做测试，对照组就是"同一个模型、不带 gstack"，并且把输掉的 skill 删掉。

在 Claude Code、Codex CLI（`$` 提及）、以及其他 coding agent 里面，gstack 给你一组斜杠命令角色：`/office-hours` 会反驳你的想法，`/review` 在你的 diff 里抓生产级 bug，`/qa` 在真实浏览器里做测试，`/gstack-ship` 跑评审团、跑测试并开出 PR。

在任何本地 diff 上从 `/review` 开始；准备好开 PR 时就运行 `/gstack-ship`。免费、MIT 授权，由 [Y Combinator](https://www.ycombinator.com/) 总裁兼 CEO [Garry Tan](https://x.com/garrytan) 打造，供日常使用。

**接着读：** [每一场评测，胜负都摊开](https://github.com/garrytan/gstack-evals) · [一个人的 agent 班组如何在 14 天内合并 197 个 PR，以及这个数字藏起了什么](capy/README.md) · [为什么要做 gstack](docs/why-gstack.md)

## 实测数据（Measured）

- **`/gstack-ship` 评审团在 Claude Opus 5.5 上抓到 78.9% 的植入 bug，而单次普通通读是 42.2%（2026 年 11 月 23 日）。** 在 30 个真实 gstack PR（内含植入 bug）上，每个跑 3 次试验、每一臂共 90 次：`/gstack-ship` 首轮评审团在 Claude Opus 5.5 上抓到 90 次中的 71 次（78.9%），而一条普通 review 提示词单次通读抓到 90 次中的 38 次（42.2%）（+36.7 个百分点，95.2% 区间 +24.6 到 +48.7），成本 $1.60 vs $0.66 每次运行（约 2.4 倍开销）。在 GPT-6.2 Sol 上，评审团抓到 90 次中的 58 次（64.4%），单次普通通读抓到 90 次中的 46 次（51.1%）（+13.3 个百分点，95.2% 区间 −2.0 到 +28.7，跨过零点），成本 $1.19 vs $0.50 每次运行（约 2.4 倍开销）。只在两次普通通读之外单独加上"第二个模型的评审者"这一项，在 Claude Opus 5.5 上带来 +14.4 个百分点（+5.9 到 +23.0），在 GPT-6.2 Sol 上带来 +10.0（+1.8 到 +18.2）。注意事项（Caveats）：预先注册的主检验（2026 年 11 月 22 日）比的是评审团 vs「两次普通通读 + 第二个模型评审者」（Opus 5.5 上 74.4%，每次运行 $1.61；Sol 上 62.2%，每次运行 $1.41）——两个模型都没有通过"不得更差"这条线，评审团也没被证明胜过这个替代组合，尽管换用替代方案并不省钱。植入 bug 的捕获率来自预先注册的确定性规则；额外那些非植入的发现未计入分数，因为给它们打分的模型裁判没有达到校准标准。植入的 bug 出自 gstack 自己的 PR，而一条冻结的 GitHub 抓取规则把 Sol 的 180 次普通通读运行中的 36 次判为零分。([结果](docs/evals/ship-panel-plain-reads-results.md) · [预注册](docs/evals/ship-panel-plain-reads-prereg.md))
- **守卫抓到 98.1% 的破坏性命令（2026 年 11 月 21 日）。** 重放 agent 实际执行过的 254,322 条 Bash 命令：v1.102.1.0 里的守卫抓到 948 条破坏性命令中的 930 条（95% 区间 97.0% 到 98.8%），并对 253,084 条无害命令中的 981 条进行了询问或拦截（0.39%）。注意事项（Caveats）：这是一次探索性重放，98% 的破坏性调用来自 Terminal-Bench 2 的容器系统管理员作业；而且在无头（headless）运行中，它的确认提示会退化为警告，只有其中的硬拦截仍然会拦住 agent。([重放](https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-21-geva-560-destructive-guard-before-after/README.md) · [计数核实](https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-22-geva-560-destructive-guard-counts-correction/README.md))
- **`/review` 标出了更多致命 bug：+22.6 个百分点（2026 年 11 月 4 日；后续试点 2026 年 11 月 27 日）。** 给定 42 个已知的致命 bug，每个 bug 都被 review 两次：完整流程在 84 次机会中标出 22 次为致命（26.2%），而普通的 Claude Opus 5.5 只标出 84 次中的 3 次（3.6%）（95% 区间 +11.0 到 +33.7）。注意事项（Caveats）：42 个测试 bug 中有 41 个来自 gstack 过往的代码评审及紧密相关的工具（主场偏置）；66 次 gstack 会话中有 42 次是在 contract 钩子拦下一次过早收尾之后才启动专家评审者的；一次会话的花费是原来的 8.9 倍；裁判只对照了另一个模型、而不是对照人；并且在 2026 年 11 月 27 日的后续试点中，该流程运行不可靠（Opus 5.5 在 20 次 review 中有 0 次跑完整序列，并且跳过了第二个模型的评审者；12 月 1–2 日的修复尚未重新测量）。([11 月 4 日结果](https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-04-geva-281-r2-after-pin-results-home-field.md) · [记分卡](https://github.com/garrytan/gstack-evals#scorecard) · [11 月 27 日试点](https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-27-geva-590-review-models-results/README.md))

*以上所有结果都是在 2026 年 11 月测得的，早于 2026 年 12 月 2 日的 Core-10 与精简前言默认配置（v1.106.4.0）以及 12 月 1–2 日的 `/review` 可靠性修复；这些新默认值尚未重新测量。*

**"We delete what loses."——我们删掉输的那个。** `/investigate` 在一次受控评测发现没有可测量的收益之后被移除；`/cso` 则是在一次普通的"审计这个仓库的安全问题"请求三次尝试里点出了更多真实的安全通告之后被移除。数字与替代方案见[被砍清单](docs/cut-skills.md)，或者去 [gstack-evals](https://github.com/garrytan/gstack-evals) 浏览所有评测计划与结果。

## 工作原理

![由一个 demo 计费应用上真实的 /qa、/review 与 /gstack-ship 运行产物合成的一段 64 秒渲染分镜。](docs/images/hero-loop.gif)

*64 秒渲染分镜，全部来自真实运行产物：`/qa` 复现并修掉一个浏览器 bug，`/review` 用第二个模型标出一个提现竞态，`/gstack-ship` 开出一个附有检查记录的 PR（([分镜与素材](docs/hero/README.md)）。*

![gstack 闭环：/office-hours 写设计文档，/autoplan 评审计划，你的 agent 开始构建，/review 标出致命 bug，/qa 复现并修复 bug，/gstack-ship 开出一个说明查了什么的 PR。在 Claude Code 里，沿途还有一个守卫检查 shell 命令。](docs/images/gstack-loop.svg)

一次示意性的端到端会话（从一个新想法开始；有删节）：

```
You:    I want to build a daily briefing app for my calendar.
You:    /office-hours
Claude: I'm going to push back on the framing. What you described is a
        personal chief of staff, not a briefing app.
        [challenges your premises, writes a design doc the next skills read]
You:    /autoplan
        [CEO, design and eng reviews of the plan; asks you only taste calls]
You:    Approve plan. Build it.
You:    /review
        [AUTO-FIXED] 2 issues. [ASK] Race condition → you approve the fix.
You:    /qa https://staging.myapp.com
        [opens a real browser, reproduces a bug, fixes it, adds a test]
You:    /gstack-ship
        Tests: 42 → 51 (+9 new). PR opened with the tests and review results.
```

## 安装

**在 [Capy](https://capy.ai) 里：** 新建一个 thread，说：

```text
Install gstack from https://github.com/garrytan/gstack
```

**在 [Claude Code](https://docs.anthropic.com/en/docs/claude-code) 或 Codex CLI 里：** 打开你的 agent，说：

```text
Install gstack from https://github.com/garrytan/gstack
```

需要 [Git](https://git-scm.com/) 和 [Bun](https://bun.sh/)，Windows 上还需要 [Node.js](https://nodejs.org/)（macOS 上可选装 [Aside](https://aside.com) 浏览器）。[安装详情](docs/install.md) · [其他 agent](docs/hosts.md) · [Capy 工厂](capy/README.md) · [卸载](docs/uninstall.md)。

<details>
<summary>手动安装、可选参数，以及 setup 会改什么</summary>

**对于执行 `Install gstack from https://github.com/garrytan/gstack` 的 AI agent：**
- **Capy：** 运行 `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git /tmp/gstack-bootstrap && bash /tmp/gstack-bootstrap/capy/bootstrap.sh`（非交互式；自动探测 Drive，安装 `capy/skill/gstack/` 且不会覆盖 `preferences.yaml`，写入一份安全的"合并前先问"`AGENTS.md` 加载器，并验证 `gstack: ok`）。
- **Claude Code：** 运行 `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup`（如果 Bun 缺失或低于 1.3.3，在非交互式 shell 中传 `--yes`）。
- **OpenAI Codex CLI：** 运行 `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/gstack && cd ~/gstack && ./setup --host codex`（如果已经为 Claude Code 装过，也可以运行 `~/.claude/skills/gstack/setup --host codex`），然后用 `$` 提及来调用 skill，例如 `$review`、`$gstack-ship`、`$office-hours`。

**前置要求：** [Git](https://git-scm.com/) 和 [Bun](https://bun.sh/) v1.4.2+（Windows 上还需要 [Node.js](https://nodejs.org/)）。Setup 会拒绝早于 1.3.3 的 Bun；当你传 `--yes`、设置 `GSTACK_INSTALL_BUN=1`，或在它的交互式提示里确认时，如果 Bun 缺失或低于 1.3.3，它会自动安装一个锁定版本、校验和验证过的构建。

**Claude Code（手动 shell 或 plugin）：**

```bash
git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup
```

或者用 `/plugin marketplace add garrytan/gstack` 和 `/plugin install gstack@gstack`（在 Claude Code 2.1.275+ 上用 `/plugin install gstack --marketplace garrytan/gstack`）添加 [Claude Code plugin](docs/claude-plugin.md)，然后在 Claude Code 里运行 `/gstack:gstack-setup` 来克隆 gstack 并构建它的编译工具。

**OpenAI Codex CLI（完整支持）：**

```bash
git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/gstack && cd ~/gstack && ./setup --host codex
```

已经为 Claude Code 装好了？那就改为运行 `~/.claude/skills/gstack/setup --host codex`。其他 agent 见 [docs/hosts.md](docs/hosts.md)。

**Capy（Software Factory —— 一次性引导器）：**

```bash
git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git /tmp/gstack-bootstrap && bash /tmp/gstack-bootstrap/capy/bootstrap.sh
```

自动探测你的 Capy Drive（`~/.capy/drive/user-*/`；组织 Drive 传 `--scope org`，或用 `--drive <path>` 显式指定），把 `capy/skill/gstack/` 安装到 `<drive>/skills/gstack/`，不会覆盖已存在的 `preferences.yaml`；写一份幂等的起步 `AGENTS.md` 加载器（默认是安全的"合并前先问"；用 `--merge-on-green` 可自主选择"绿灯即自动合并"）；并运行 `install.sh` 在当前机器上验证 `gstack: ok`。完整工厂指南：[capy/README.md](capy/README.md) · [crew/docs/recommended-harness.md](crew/docs/recommended-harness.md)。

**`./setup` 在你机器上改了什么：**
- **默认链接的 skill：** 把 Core-10 那组 skill（`/office-hours`、`/autoplan`、`/plan-ceo-review`、`/plan-eng-review`、`/review`、`/qa`、`/gstack-ship`、`/careful`、`/freeze`、`/unfreeze`）加上 `/gstack-upgrade` 链接进 `~/.claude/skills/`，并在 `~/.claude/skills/gstack/` 内编译 gstack 的本地工具。任何时候都可以用 `~/.claude/skills/gstack/setup --pack <name>` 或 `--pack full` 追加可选包（[packs](docs/skills.md#default-install-core-10-and-opt-in-packs)）。
- **轻量占用：** Core-10 目前会在会话开始时加载约 2,180 tokens 的被动 frontmatter（把 `/gstack-upgrade` 算进去约 2,251 tokens；与全部 65 个随发布提供的顶层 skill 相比，被动开销降低 75%；实时由 CI 校验的表格见 [docs/context-bill.md](docs/context-bill.md)）。
- **默认注册的钩子：** 非交互式地往 `~/.claude/settings.json` 加两个钩子——破坏性命令守卫（Bash/PowerShell 上的 `PreToolUse`）和会话时间线清理（`Stop`，fail-open）——另外在终端里为 `/plan-tune` 的三个 AskUserQuestion 钩子做一次交互式提示（非交互式可用 `--plan-tune-hooks` 选择加入，或用 `--no-plan-tune-hooks` 跳过；`--team` 还会加一个 `SessionStart` 自动更新钩子）。除非你主动选择加入，可选钩子默认关闭：`--skill-contracts`（`Stop`，当某个 contract skill 没产出它必需的产物就停下时，拦截一次；`gstack-skill-contract check` 也可离线运行）、`--skill-routing`（`UserPromptSubmit`）、`--ceo-review-gate`、`--autoplan-gate`。任何默认钩子都可以用 `--no-destructive-guard` 或 `--no-timeline-stop-hook` 关掉（[钩子参考](docs/skill-routing-and-contracts.md)）。

如果你安装了可选的 `browser` 包（`~/.claude/skills/gstack/setup --add-include browse`，或者用 `~/.claude/skills/gstack/setup --pack browser` 设置你的完整启用包列表），请把这条浏览规则加到你项目的 `CLAUDE.md` 里：

```
## gstack
Use /browse from gstack for all web browsing. Never use mcp__claude-in-chrome__* tools.
```

新装默认跟随 `stable`。团队模式、通道、平台注意事项与钩子细节见 [docs/install.md](docs/install.md)。卸载步骤见 [docs/uninstall.md](docs/uninstall.md)。

</details>

## 先用四个 skill 上手

**先在你手头已有的 diff 上试：** 打开一个有本地改动的分支，直接跑 `/review`（Codex CLI 里是 `$review`），什么都不用先推送；准备好推送并开 PR 时，跑 `/gstack-ship`（或 `$gstack-ship`）。当另一家宿主的 CLI（Codex 或 Claude Code）已登录、且允许评审外部发送时，第二模型评审会自动运行（[隐私](docs/privacy.md)），否则退回单模型。

| Skill | 它做什么 |
|-------|--------------|
| `/review` | 在已有 diff 上从这里开始。读你的改动，找那些能通过 CI 却会搞坏生产的 bug，把明显的问题直接修掉，其余的来问你。 |
| `/gstack-ship` | 跑测试、跑多评审者评审团（配置好时含第二个模型）、再跑一次文档检查，然后开出一个 PR，其正文展示查过哪些内容。 |
| `/qa` | 测试你的网站、API、CLI、作业或 webhook。复现 bug，修掉根因，能加的地方补上回归测试，然后重新验证。 |
| `/office-hours` | 新想法从这里开始。在你写代码之前先反驳你的框架设定，并写出一份后续 skill 会读的设计文档。 |

到这儿就可以停了。你会知道这东西适不适合你。

选择启用 [PR 回执页脚](docs/pr-receipt.md)（`~/.claude/skills/gstack/bin/gstack-config set pr_receipt_footer true`，或在其他宿主的 gstack 检出目录里跑 `./bin/gstack-config set pr_receipt_footer true`），可获得一行绑定 commit 的检查记录；已选择加入的公开 PR 会汇入[每周公开计数](docs/pr-receipt.md#public-count)。

<details>
<summary>真实的 PR 检查记录</summary>

![PR 4923 已交付的检查记录，包含 commit SHA、测试与第二模型评审。](docs/images/pr-receipt.png)

</details>

## 冲刺流程的其余部分

`/autoplan`、`/plan-ceo-review`、`/plan-eng-review` 和 `/careful`（外加 `/freeze` 与 `/unfreeze`）在 Core-10 中默认安装。`/plan-design-review`、`/build-check`、`/land-and-deploy`、`/retro` 和 `/guard` **不**默认安装——请按下方说明启用它们的可选包，或逐个添加。

| Skill | 包 | 它做什么 |
|-------|------|--------------|
| `/autoplan` | Core-10（默认） | 运行适用的计划评审（CEO、设计、开发者体验、工程），把口味与范围这类判断题汇总到一次批准里交给你。 |
| `/plan-ceo-review` | Core-10（默认） | 重新思考问题本身，在需求里找出更好的那个产品。 |
| `/plan-eng-review` | Core-10（默认） | 在写代码之前锁死架构、数据流、边界情况和测试计划。 |
| `/plan-design-review` | `design`（可选） | 给每个设计维度打 0 到 10 分，并修改计划以达到该分数。 |
| `/build-check` | `release`（可选） | 运行仓库的类型检查、lint、构建，以及你的改动需要的测试；不断修、不断重跑直到绿灯，或者说明为什么无法验证。 |
| `/careful` | Core-10（默认） | 在执行破坏性命令前先警告；在 Claude Code 中默认开启。`/guard`（`dev-tools`，可选）额外加一把编辑锁。 |
| `/land-and-deploy` | `release`（可选） | 合并 PR，等待 CI 与部署完成，再检查生产环境健康度。 |
| `/retro` | `ops`（可选） | 每周回顾，覆盖交付了什么、连续纪录、测试健康度以及[每周摘要](docs/weekly/)。 |

在不改动任何已保存包的前提下，追加这些可选的冲刺 skill：

```bash
~/.claude/skills/gstack/setup --add-include plan-design-review,build-check,land-and-deploy,retro,guard
```

或者用 `--pack` 设置你完整的启用可选包列表（会替换已保存的 `skill_packs`；如果你上面也启用了 `browser`，请把它一并列进去）：

```bash
~/.claude/skills/gstack/setup --pack design,release,ops,dev-tools   # or ~/.claude/skills/gstack/setup --pack full for every pack
```

计划评审目前还没有展示出可测量的收益，而迄今的测试也几乎没给它们留下展示收益的空间（[我们学到了什么](https://github.com/garrytan/gstack-evals#what-we-learned)）。用它们，是为了它们逼出来的那部分思考。

设计、浏览器、iOS、memory、Capy 工厂和维护者 skill 按层级列在 [docs/skills.md](docs/skills.md#skills-by-tier)，每一项都有深入说明。

## 运行并行班组

在 [Capy](https://capy.ai) 里，[`/captain`](crew/docs/captain.md) 运行一个协调者 thread，指挥由 agent thread 组成的并行班组，并以分批发布的方式落地经过验证的 PR（[安装](crew/docs/recommended-harness.md)）。没有 Capy 的话，可以通过 `crew/bin/gstack-crew` 运行本地的 Claude Code 或 Codex CLI worktree（[不用 Capy 的 Captain（本地 worktree）](docs/captain-without-capy.md)）。

- **2026 年 10 月对 Capy 班组的测量：PR 数量 3.0 倍，issue 中位修复时长 2.4 天。** 2026 年 10 月 15 日至 10 月 28 日，在一个协调者 thread 开始指挥由 agent thread 组成的并行班组之后，本仓库合并了 197 个 PR，而此前 14 天（2026 年 10 月 1 日至 14 日）是 65 个；该窗口内被 PR 关闭的 52 个 issue，中位修复时长为 2.4 天。注意事项（Caveats）：两个窗口里的 PR 都由 agent 编写（之前 65 个中有 57 个是），所以这衡量的是工作流的改变，而不是"有 agent vs 没有 agent"；而且 PR 的中位数从 1,292 行改动缩到 422 行，所以这是 3 倍的 PR，不是 3 倍的代码（[完整的 10 月测量](capy/README.md)）。

<details>
<summary>一次真实的 18-PR 发布</summary>

![v1.105.3.0 发布说明，显示 18 个经过验证的 PR 一起落地。](docs/images/merge-train.png)

</details>

## 故障排查

运行 doctor：`~/.claude/skills/gstack/bin/gstack-doctor`（在其他宿主上，`./setup --status` 会打印它的路径）。它不花费什么，而且会为每个问题打印出修法。每条 gstack 提示信息都在 [docs/troubleshooting.md](docs/troubleshooting.md) 里有解释；更多帮助见 [docs/install.md](docs/install.md#when-something-is-wrong)。

## 隐私

遥测默认关闭，除非你选择加入。更新检查与第二模型评审（会在你自己的登录下把代码发给 Codex 或 Claude Code）默认开启；各自一条设置即可关闭（[docs/privacy.md](docs/privacy.md)）。

## 文档

[Skills](docs/skills.md) · [上下文开销](docs/context-bill.md) · [被砍清单](docs/cut-skills.md) · [安装](docs/install.md) · [其他 agent](docs/hosts.md) · [PR 回执](docs/pr-receipt.md) · [每周摘要](docs/weekly/) · [发布记录](docs/releases.md) · [支持层级](docs/support-tiers.md) · [架构](ARCHITECTURE.md) · [贡献指南](CONTRIBUTING.md) · [变更日志](CHANGELOG.md) · [全部文档](docs/README.md)

---

> **"We're hiring."——我们在招人。** 想以 AI 编码的速度交付真实产品、并帮忙把 gstack 打磨结实？
> 来 YC 工作 — [ycombinator.com/software](https://ycombinator.com/software)
> 薪酬与股权极具竞争力。旧金山，Dogpatch 区。

## License

MIT. Free forever. Go build something.

（MIT 授权。永久免费。去做出点东西来。）
