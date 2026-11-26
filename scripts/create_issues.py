#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键导入「构建 AI 原生企业」首批 GitHub Issues。

用法：
  1. 安装并登录 GitHub CLI： gh auth login
  2. 先预演（不创建）：       python3 scripts/create_issues.py --dry-run
  3. 正式导入：               python3 scripts/create_issues.py
     可选： --repo owner/name （默认 cosmoxone/ai-native-enterprise）

特性：
  - 自动创建 module-0x / research / data / case / translation 标签（已存在则跳过/更新）
  - 按标题查重，重复运行不会创建重复 issue
  - 每条 issue 正文对应 v1/ 提纲编号，含研究问题、建议产出与参考起点
"""

import argparse
import json
import subprocess
import sys
import time

DEFAULT_REPO = "cosmoxone/ai-native-enterprise"

# 自定义标签（GitHub 默认已含 good first issue / help wanted / documentation）
LABELS = {
    "research":      ("0E8A16", "需要调研、取证或实验验证"),
    "data":          ("1D76DB", "数据收集、清洗与核验"),
    "case":          ("5319E7", "案例研究或一线复盘"),
    "translation":   ("FBCA04", "翻译与国际化"),
    "module-01":     ("BFD4F2", "01 全量AI业务落地"),
    "module-02":     ("C5DEF5", "02 多Agent协同"),
    "module-03":     ("D4C5F9", "03 最佳实践沉淀"),
    "module-04":     ("FBCA04", "04 前沿工具雷达"),
    "module-05":     ("FEF2C0", "05 Token经济"),
    "module-06":     ("BFDADC", "06 全球标杆"),
    "module-07":     ("F9D0C4", "07 营销/研发专线"),
}

FOOTER = (
    "\n\n---\n"
    "认领方式：在本 issue 评论「认领」。提交前请阅读 "
    "[CONTRIBUTING.md](../blob/main/CONTRIBUTING.md)；"
    "事实/观点/假设分开标注，数据附来源、口径与访问日期，公开内容需脱敏。"
)

# (标题, [标签], 提纲编号, 要回答的问题, 建议产出, 参考起点)
ISSUES = [
    (
        "[01-1] 统一「全量 / 落地 / 成熟度」的定义与判定标准",
        ["research", "module-01"],
        "01-1、01-2、01-3",
        "「全量业务场景」的盘点单位到底是全员任务、端到端流程还是全产品触点？"
        "L1–L5 成熟度分层与「上线/采用/业务结果/可复用」四档成功定义如何统一？",
        "一份术语与判定标准文档；一张成熟度分级对照表（含各框架来源与局限）。",
        "v1/01-full-ai-business-landing.md 第1章；V0 同文件第1节。",
    ),
    (
        "[05-4] 建立 Token→单次任务成本→单位经济（UE）通用公式与计量字段",
        ["research", "data", "module-05"],
        "05-4、05-4.1/4.2",
        "如何把整棵调用树的 token 成本归集到每任务、每工单、每用户、每订单，"
        "并形成可计算的毛利与盈亏平衡模型？",
        "通用成本公式、计量台账字段表、一个脱敏示例模型（CSV/表格）。",
        "templates/05-token-unit-economics.md；data/model-token-prices.csv。",
    ),
    (
        "[03-2] 制定案例数据核验清单与「注水」识别规则",
        ["research", "good first issue", "module-03"],
        "03-2、03-2.3/2.4",
        "案例中的效率/成本数字需要哪些口径、周期、样本、对照与全成本证据？"
        "如何识别用生成时长代替端到端周期、用调用量代替业务结果等常见注水？",
        "可勾选的核验清单 + 正反例对照表，并入案例模板。",
        "v1/03-best-practices-knowledge-sharing.md 第2章；templates/03-case-study-template.md。",
    ),
    (
        "[06-1] 定稿标杆研究的样本范围、信源分级与公司模板",
        ["research", "module-06"],
        "06-1、06-2",
        "模型平台型/企业应用/业务重构/中国与亚太样本如何取舍？"
        "A–D 信源分级与七维对标框架如何落地为统一模板？",
        "样本清单与纳入/排除标准；定稿版公司研究模板与来源引用规范。",
        "v1/06-global-benchmarks.md；templates/06-benchmark-company-template.md。",
    ),
    (
        "[data] 建立工具雷达与 Token 价格表的季度核验/更新机制",
        ["data", "good first issue"],
        "data/README",
        "两张数据表如何按季度复核价格、版本、许可与雷达状态？"
        "企业费率卡、云托管价、第三方转引如何区分标注？",
        "更新流程文档、核验日期/核验人字段、季度更新 PR 模板；先完成一轮现存快照二次核验。",
        "data/README.md、data/tool-radar-first-batch.csv、data/model-token-prices.csv。",
    ),
    (
        "[01-8] 分行业场景地图：优先制造、物流仓储、金融三个方向",
        ["research", "help wanted", "module-01"],
        "01-8",
        "各行业核心价值链、高频高价值 AI 场景与典型监管/数据约束是什么？",
        "一行业一子文件（价值链→场景→约束→参考），先交付制造、物流、金融三份初稿。",
        "v1/01-full-ai-business-landing.md 第8章。",
    ),
    (
        "[02-10] 多 Agent 拓扑在同一任务集上的成本/延迟/质量 Benchmark",
        ["research", "module-02"],
        "02-10、02-2",
        "主管制、并行扇出、对等辩论、流水线等拓扑在真实任务上的 token、延迟、"
        "成功率与干预率差异如何？是否存在最优管理幅度？",
        "可复现实验设计：任务集、评测指标、脚手架、原始结果与分析。",
        "v1/02-multi-agent-collaboration.md 第2、10章。",
    ),
    (
        "[04-2] 补全企业级工具分类：国内厂商、开源与 AgentOps/安全",
        ["data", "good first issue", "module-04"],
        "04-2、04-8",
        "14 个工具类别中，国内可采购/可私有化的代表产品与成熟开源项目有哪些？"
        "部署形态、模型依赖、合规资质与定价口径如何？",
        "向 tool-radar CSV 提交新条目（每行附官网/来源与核验状态），并标注 POC 状态。",
        "data/tool-radar-first-batch.csv；v1/04-frontier-tools-radar.md。",
    ),
    (
        "[07-A] 营销获客专线 8–12 周战役复盘（需真实或脱敏数据）",
        ["case", "help wanted", "module-07"],
        "07-A、07-0",
        "内容供应链、投放实验、线索评分/SDR、转化运营等场景中，"
        "哪些真正带来 CAC/转化率/ROAS 改善？踩过哪些合规与事故坑？",
        "一份按战役模板写的脱敏复盘：基线、实验、结果、成本、失败、可复用资产。",
        "templates/07-marketing-battle-plan.md；v1/07-marketing-rd-taskforce.md A 部分。",
    ),
    (
        "[07-B2] 核验 DORA 最新报告：AI 与交付吞吐、稳定性的证据口径",
        ["research", "module-07"],
        "07-B2、07-B4",
        "DORA 各年度关于 AI 采用、吞吐量、变更失败率/稳定性的结论与样本、"
        "相关性边界是什么？如何避免把个体编码提速等同于系统交付改善？",
        "带原始出处与年份的证据摘要；研发效能指标（DORA+补充指标）定义表。",
        "v1/07-marketing-rd-taskforce.md B2/B4；templates/07-rd-delivery-baseline.md。",
    ),
    (
        "[05-10] 调研真实企业 Agentic 任务的 token、步数与成本分布",
        ["research", "data", "module-05"],
        "05-3、05-10.2/10.3",
        "真实业务流程中单次 Agentic 任务的平均/P95 token、步数、返工与验证成本占比、"
        "成本方差有多大？",
        "脱敏样本数据集或区间综述；成本驱动因子与优化手段（路由/缓存/上下文外置）效果。",
        "v1/05-first-principles-token-economy.md 第3、10章。",
    ),
    (
        "[06-3] Klarna 案例时间线：从「全面 AI 优先」到人机协同修正",
        ["research", "case", "module-06"],
        "06-3.5",
        "Klarna 在客服自动化、FTE 替代、员工结构、人均收入与服务质量上的公开数据"
        "如何随时间变化？重新招聘人工等反转的原因与口径是什么？",
        "一份公司深度案例（统一模板），所有关键数字附财报/权威媒体来源与时间。",
        "v1/06-global-benchmarks.md 3.5；templates/06-benchmark-company-template.md。",
    ),
    (
        "[03-5] 知识资产 L1–L5 分层的质量门槛、评审人与更新机制",
        ["research", "module-03"],
        "03-5",
        "从资讯、案例、Playbook、可运行资产到平台服务，每层的准入标准、"
        "评审责任、有效期与退役规则如何设计？",
        "分层治理表与资产元数据/生命周期字段；可在知识库或 Git 中落地的流程建议。",
        "v1/03-best-practices-knowledge-sharing.md 第4、5章。",
    ),
    (
        "[02-3] MCP、A2A 等 Agent 互操作协议现状综述",
        ["research", "good first issue", "module-02"],
        "02-3",
        "MCP、A2A、ANP、AGNTCY、ACP 等协议各自解决什么层的问题？"
        "在身份信任、任务生命周期、流式/长任务、版本兼容上的成熟度如何？",
        "协议对比表 + 典型实现/官方规范链接 + 一个最小互通示例（可选）。",
        "v1/02-multi-agent-collaboration.md 第3、9章。",
    ),
    (
        "[04-6] SaaS / VPC / 私有化三种形态的 TCO 与盈亏边界模型",
        ["research", "data", "module-04"],
        "04-6、04-3.5",
        "不同调用规模、数据敏感度与合规要求下，三种部署形态的订阅、集成、"
        "运维、算力与退出成本如何比较？盈亏平衡点受哪些变量影响？",
        "TCO 测算表（含假设页与敏感性），并标注数据来源与适用行业。",
        "v1/04-frontier-tools-radar.md 第6章；templates/05-token-unit-economics.md。",
    ),
    (
        "[07-A2] GEO / AI 搜索流量对获客成本与内容策略的影响",
        ["research", "module-07"],
        "07-A2.1",
        "生成式引擎优化（GEO）与传统 SEO 的机制差异是什么？"
        "AI 回答带来的流量质量、转化率与 CAC 变化有无可量化证据？",
        "GEO 研究综述 + 可执行实验设计（监测指标、对照、内容结构假设）。",
        "v1/07-marketing-rd-taskforce.md A2/A5。",
    ),
    (
        "[01-7] 场景价值实现：三层指标与 ROI 台账的实际使用与归因",
        ["data", "module-01"],
        "01-7、01-4.6",
        "技术/采纳/业务三层指标如何落到一张可维护的 ROI 台账？"
        "在缺少严格对照组时如何做可信归因？",
        "ROI 台账模板（含公式与示例行）+ 归因方法选择指南；欢迎脱敏实测反馈。",
        "v1/01-full-ai-business-landing.md 第4.6、7章；templates/01-use-case-card.md。",
    ),
    (
        "[i18n] V1 总纲与 01、05 篇英文翻译（面向全球共建者）",
        ["translation", "good first issue"],
        "v1/README、01、05",
        "将 V1 总纲、全量落地与 Token 经济两篇译为英文，术语保持一致"
        "（enterprise / token / agent / use case 等）。",
        "对应 .en.md 文件或 i18n 目录；建立术语表初稿。",
        "v1/README.md、v1/01-full-ai-business-landing.md、v1/05-first-principles-token-economy.md。",
    ),
    (
        "[community] 补齐 Issue/PR 模板与行为准则（Code of Conduct）",
        ["documentation", "good first issue"],
        "社区基建",
        "为七篇提纲的认领、数据提交、案例提交提供标准化表单，"
        "并引入一份行为准则（如 Contributor Covenant）。",
        ".github/ISSUE_TEMPLATE 与 PULL_REQUEST_TEMPLATE；CODE_OF_CONDUCT.md。",
        "CONTRIBUTING.md；issues/README.md。",
    ),
    (
        "[05-2] 扩充 Token 价格历史：更多厂商、上下文阶梯、缓存与推理计价",
        ["data", "good first issue", "module-05"],
        "05-2.4/2.5/2.6",
        "在现有 OpenAI/Anthropic/Google/DeepSeek/通义基础上，补全 Meta 开源、"
        "xAI、Mistral 等及国内更多模型；区分输入/输出/缓存读写/推理 token、"
        "长上下文阶梯、峰谷与渠道价。",
        "向 model-token-prices.csv 提交核验行（官方来源+访问日期+核验状态），"
        "并记录价格变动生效日。",
        "data/model-token-prices.csv、data/README.md。",
    ),
]


def run(cmd, dry=False):
    if dry:
        return 0, ""
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"  ! 命令失败: {' '.join(cmd)}\n    {p.stderr.strip()[:300]}", file=sys.stderr)
    return p.returncode, p.stdout.strip()


def ensure_labels(repo, dry):
    print("== 确保自定义标签存在 ==")
    for name, (color, desc) in LABELS.items():
        run(["gh", "label", "create", name, "--color", color,
             "--description", desc, "--repo", repo, "--force"], dry)
    print("   标签就绪（dry-run 跳过实际调用）" if dry else "   完成")


def existing_titles(repo, dry):
    if dry:
        return set()
    code, out = run(["gh", "issue", "list", "--repo", repo, "--state", "all",
                     "--limit", "1000", "--json", "title"], False)
    if code != 0:
        print("无法读取现有 issue，终止以避免重复创建。", file=sys.stderr)
        sys.exit(2)
    try:
        return {x["title"] for x in json.loads(out or "[]")}
    except json.JSONDecodeError:
        return set()


def make_body(ref, question, output, source):
    return (
        f"**提纲编号**：{ref}\n\n"
        f"## 要回答的问题\n{question}\n\n"
        f"## 建议产出\n{output}\n\n"
        f"## 参考起点\n{source}"
        f"{FOOTER}"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--dry-run", action="store_true", help="只打印，不创建")
    ap.add_argument("--no-labels", action="store_true", help="跳过标签创建")
    args = ap.parse_args()

    print(f"目标仓库：{args.repo}  模式：{'DRY-RUN' if args.dry_run else '正式导入'}\n")

    if not args.dry_run:
        if subprocess.run(["gh", "auth", "status"], capture_output=True).returncode != 0:
            print("未检测到 gh 登录，请先运行：gh auth login", file=sys.stderr)
            sys.exit(1)
        if not args.no_labels:
            ensure_labels(args.repo, args.dry_run)

    existed = existing_titles(args.repo, args.dry_run)
    created = skipped = 0

    for i, (title, labels, ref, q, out, src) in enumerate(ISSUES, 1):
        body = make_body(ref, q, out, src)
        if title in existed:
            print(f"[{i:02d}] 跳过（已存在）：{title}")
            skipped += 1
            continue
        print(f"[{i:02d}] {'[预演] ' if args.dry_run else ''}{title}  {labels}")
        if not args.dry_run:
            cmd = ["gh", "issue", "create", "--repo", args.repo,
                   "--title", title, "--body", body]
            for lb in labels:
                cmd += ["--label", lb]
            code, url = run(cmd)
            if code == 0:
                created += 1
                print(f"      -> {url}")
                time.sleep(0.6)
            else:
                print("      创建失败，继续下一条。")

    print(f"\n完成：新建 {created}，跳过 {skipped}，共 {len(ISSUES)} 条。")
    if args.dry_run:
        print("确认无误后去掉 --dry-run 正式导入。")


if __name__ == "__main__":
    main()
