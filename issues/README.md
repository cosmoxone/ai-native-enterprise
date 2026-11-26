# 首批 Issues 导入包

这里是「构建 AI 原生企业」的第一批 20 个共建任务，按 [V1 提纲](../README.md) 编号组织。完整 issue 正文（要回答的问题、建议产出、参考起点、认领说明）由脚本 [`../scripts/create_issues.py`](../scripts/create_issues.py) 生成。

## 一键导入（GitHub CLI）

```bash
# 1. 登录（只需一次）
gh auth login

# 2. 预演，不真正创建
python3 scripts/create_issues.py --dry-run

# 3. 正式导入到 cosmoxone/ai-native-enterprise
python3 scripts/create_issues.py
```

脚本会自动创建 `research`、`data`、`case`、`translation`、`module-01~07` 标签，并按标题查重，可重复运行。若仓库不在默认地址，用 `--repo owner/name` 指定。

也可以在 GitHub 网页手动 New issue，按下表填写标题与标签，正文对照根目录 V1 提纲（`01-*.md`～`07-*.md`）对应章节展开。

## 任务清单

| # | 标题 | 标签 | 编号 |
|---|------|------|------|
| 1 | [01-1] 统一「全量/落地/成熟度」定义与判定标准 | research, module-01 | 01-1 |
| 2 | [05-4] Token→任务成本→单位经济公式与计量字段 | research, data, module-05 | 05-4 |
| 3 | [03-2] 案例数据核验清单与注水识别规则 | research, good first issue, module-03 | 03-2 |
| 4 | [06-1] 定稿标杆样本、信源分级与公司模板 | research, module-06 | 06-1 |
| 5 | [data] 工具雷达与 token 价格季度核验机制 | data, good first issue | data |
| 6 | [01-8] 分行业场景地图：制造/物流/金融 | research, help wanted, module-01 | 01-8 |
| 7 | [02-10] 多 Agent 拓扑成本/延迟/质量 Benchmark | research, module-02 | 02-10 |
| 8 | [04-2] 工具分类补全：国内厂商与开源 | data, good first issue, module-04 | 04-2 |
| 9 | [07-A] 营销专线 8–12 周战役复盘（脱敏） | case, help wanted, module-07 | 07-A |
| 10 | [07-B2] 核验 DORA 最新报告证据口径 | research, module-07 | 07-B2 |
| 11 | [05-10] Agentic 任务 token/步数/成本分布 | research, data, module-05 | 05-10 |
| 12 | [06-3] Klarna 人机协同修正时间线与财报 | research, case, module-06 | 06-3 |
| 13 | [03-5] 知识资产 L1–L5 分层门槛与生命周期 | research, module-03 | 03-5 |
| 14 | [02-3] MCP/A2A 等互操作协议现状综述 | research, good first issue, module-02 | 02-3 |
| 15 | [04-6] SaaS/VPC/私有化 TCO 与盈亏边界 | research, data, module-04 | 04-6 |
| 16 | [07-A2] GEO 对获客成本与内容策略的影响 | research, module-07 | 07-A2 |
| 17 | [01-7] 三层指标与 ROI 台账实际使用/归因 | data, module-01 | 01-7 |
| 18 | [i18n] V1 总纲与 01/05 篇英文翻译 | translation, good first issue | i18n |
| 19 | [community] Issue/PR 模板与行为准则 | documentation, good first issue | community |
| 20 | [05-2] 扩充 token 价格历史与计价维度 | data, good first issue, module-05 | 05-2 |

## 标签建议

- 类型：`research`（调研）、`data`（数据）、`case`（案例）、`translation`（翻译）、`documentation`、`good first issue`、`help wanted`。
- 模块：`module-01` … `module-07`，与七篇提纲一一对应。
- 优先级（可选追加）：`P0`、`P1`、`P2`。首批 1–5 为 P0，6–17 为 P1，18–20 为社区基建/补充。

后续每完成一轮调研，可按 V1 提纲（根目录各篇）末尾的「待研究问题」继续追加 issue。
