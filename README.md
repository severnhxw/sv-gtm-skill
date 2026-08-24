# SV-GTM v2.2.1 — AI 产品商业化经营系统

**让 AI 先判断「值不值得做、能不能赚钱」，再回答「怎么上市」。**

> An evidence-backed GTM operating system for product, brand, marketing, and business decisions—not another launch-plan prompt.

[![Release](https://img.shields.io/github/v/release/severnhxw/sv-gtm-skill)](https://github.com/severnhxw/sv-gtm-skill/releases)
[![License](https://img.shields.io/github/license/severnhxw/sv-gtm-skill)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/severnhxw/sv-gtm-skill?style=social)](https://github.com/severnhxw/sv-gtm-skill/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/severnhxw/sv-gtm-skill?style=social)](https://github.com/severnhxw/sv-gtm-skill/forks)

[同题对比](examples/gtm-prompt-vs-sv-gtm.md) · [3分钟完整案例](examples/portable-espresso-maker.md) · [安装](#3分钟开始) · [English](#english) · [参与贡献](CONTRIBUTING.md)

![普通 GTM Prompt 与 SV-GTM 输出对比](assets/gtm-vs-prompt.svg)

### 一眼看懂

| 完整GTM | 强制算生意 | 17个经营角色 | 决策门禁 |
|---|---|---|---|
| 市场→需求→竞争→产品→上市→复盘 | 销量、单台经济、渠道利润、回本点 | 1个总控 + 16个专业Agent | Go / 有条件通过 / 返工 / 暂停 / No-Go |

> **同一个新品 Brief：普通 Prompt 给出“达人种草 + 电商承接”；SV-GTM 给出 12 个月三情景销量、$28 单台贡献利润、30,358 台回本点、获客成本边界和有条件通过决策。** 所有数字均为合成演示。

**→ [查看完整同题对比](examples/gtm-prompt-vs-sv-gtm.md) · [挑战其中一个假设](https://github.com/severnhxw/sv-gtm-skill/issues/new?template=challenge_assumption.yml)**

### v2.2.1：中文优先的经营财务智能体

现在仓库同时提供两个可独立安装的 Skill：

| Skill | 适用任务 | 核心交付 |
|---|---|---|
| [`sv-gtm`](sv-gtm/) | 完整新品商业化 | 市场、需求、品牌、产品、营销、经营测算、上市与复盘 |
| [`sv-gtm-business-case`](sv-gtm-business-case/) | 深度经营财务建模 | 收入桥、管理损益、单台/渠道经济、CAC/BOM/价格红线、回本、资金与决策卡 |

经营财务 Skill 内含一份公式驱动的17张工作表中文 Excel 模板。工作表名称、输入字段、利润科目、公式说明、校验状态和操作指引全部中文化；GMV、GSV、CAC、BOM等缩写仅作为行业对照保留。输入集中、公式可追溯、校验独立可见；示例假设未获人工确认时，模型会自动显示“警告/暂停”，不会伪造通过。

![SV-GTM Business Case 管理损益与决策卡](assets/business-case-management-pnl.png)

**→ [下载 Excel 模板](sv-gtm-business-case/assets/sv-gtm-business-case-template.xlsx)**

```text
$skill-installer install https://github.com/severnhxw/sv-gtm-skill/tree/main/sv-gtm
```

## 中文介绍

SV-GTM 不是一个“帮你写上市方案”或“生成几条营销建议”的 Prompt。

它是一套面向新品商业化的端到端 Agent Skill：保留市场研究、消费者洞察、竞争分析、内部诊断、产品定义、经营财务、定价、渠道、供应、五点三包和经营复盘；v2.2.1 把独立经营财务智能体与 Excel 模型升级为中文优先版本。

三条主链协同经营：**市场机会链**判断做什么，**营销增长链**解释消费者为何关注、相信和购买，**商业经营链**验证产品与增长是否赚钱。

> **不只是把产品做出来、推上市，而是判断什么值得做，并把产品做成一门算得过来的生意。**

### 30秒看懂它的不同

| 普通GTM Prompt | SV-GTM |
|---|---|
| 输出市场与营销建议 | 输出完整商业化决策链 |
| 先定义产品，再看赚不赚钱 | 从目标ASP与贡献利润倒推BOM和规格 |
| 不确定数字也可能写得很精确 | 强制标记事实、估算、推演、假设和待验证 |
| 一个Agent包办全部工作 | 16个专业Agent + 1个Orchestrator按依赖协作 |
| 只给方案 | 给Go、Conditional Go、Rework、Hold或No-Go |
| 上市即结束 | T+7/30/60/90/180持续经营复盘 |
| 营销等于文案和投放 | 心理→品牌→内容→增长→利润形成闭环 |

[打开完整可复现对比案例](examples/gtm-prompt-vs-sv-gtm.md)，查看同一 Brief 如何从泛化建议变成带证据状态、经营模型、返工条件和人工门禁的决策。

### 为什么值得使用

- **从机会到经营闭环**：覆盖市场、消费者、竞争、自身能力、产品定义、商业测算、上市和复盘。
- **营销成为第二条主链**：Consumer Psychology、Brand Strategy、Content Strategy和Growth Marketing不是零散建议，而是前后依赖的系统。
- **内容有硬门禁**：每个方向必须通过Stop / Stay / Believe / Want / Act，并明确受众、Trigger、Hook、证据、平台、CTA和KPI。
- **增长受利润约束**：Demand Creation和Demand Capture分账经营；CAC、CVR和媒介假设必须回写Business Case。
- **强制“算生意”**：12个月销量、Unit Economics、渠道经济、贡献利润、Break-even和敏感性分析是核心层。
- **倒着定义产品**：从目标ASP与贡献利润反推可承受的获客、渠道、售后和BOM成本。
- **证据纪律**：明确区分事实、估算区间、理论推演、策略假设和待验证项。
- **17角色原生设计**：内置Orchestrator，以及市场、洞察、心理、品牌、竞争、产品、财务、内容、增长、定价、供应、渠道、风险和复盘等专业Agent。
- **可局部返工**：Business Case不成立时只退回产品、定价或渠道模块，不推倒整份方案。
- **Human Gate**：最终价格、量产、上市日期、重大投入和退出仍由人批准。

### 3分钟开始

#### 方式一：通过Codex Skill Installer安装

在Codex中运行：

```text
$skill-installer install https://github.com/severnhxw/sv-gtm-skill/tree/main/sv-gtm
```

重启Codex后调用：

```text
使用 $sv-gtm 分析一个售价199美元的便携咖啡机新品。
市场：美国；渠道：Amazon + DTC。
请完成消费者购买动机、品牌定位、产品定义、内容母题、
增长模型、12个月销量、单位经济性、Break-even、五点三包和Go/No-Go建议。
未提供的数据必须标记为假设，不得虚构事实。
```

#### 方式二：手动安装

```bash
git clone https://github.com/severnhxw/sv-gtm-skill.git
mkdir -p ~/.codex/skills
cp -R sv-gtm-skill/sv-gtm ~/.codex/skills/sv-gtm
```

只安装经营财务智能体：

```text
$skill-installer install https://github.com/severnhxw/sv-gtm-skill/tree/main/sv-gtm-business-case
```

调用示例：

```text
使用 $sv-gtm-business-case 为这个新品建立12个月经营模型。
请区分GMV、GSV和收入，计算店铺利润与BU可控利润，
输出Target CAC、Break-even CAC、Floor ASP、Maximum BOM、
回本销量、资金占用、敏感性排序和最终Decision Card。
所有缺失数字必须标记为假设，并列出MODEL WARNING。
```

完整效果见[便携咖啡机合成案例](examples/portable-espresso-maker.md)。案例只用于展示框架，所有数字均为合成假设。

### 三条主链与十层工作流

```text
市场机会链：市场 → 需求 → 竞争 → 自身 → 产品机会
营销增长链：洞察 → 心理 → 品牌 → 内容 → 增长
商业经营链：产品 → Business Case → 上市 → 复盘
                         ↑        ↓
                   CAC / CVR / 贡献利润
```

1. 项目Brief
2. Market Intelligence：看大盘
3. Consumer Intelligence：看需求
4. Competition Intelligence：看竞争
5. Internal Diagnosis：看自己
6. Brand & Product Definition：定品牌、定产品
7. Business Case：算生意
8. Launch Management：定节奏与“五点”
9. 三包、营销增长与GTM作战
10. Post-launch Review：经营复盘

### 适合谁

- 新品GTM与产品商业化负责人
- 产品经理、创业者与独立开发者
- 战略、市场研究和经营分析团队
- 正在构建业务型AI Agent或多Agent工作流的开发者
- 希望Agent在给建议之前先验证证据和经济性的团队

### 参与项目

- 有使用问题或发现漏洞：提交[Issue](https://github.com/severnhxw/sv-gtm-skill/issues)
- 想贡献行业案例、Schema或翻译：阅读[贡献指南](CONTRIBUTING.md)
- 想讨论方法、展示结果或提问：进入[Discussions](https://github.com/severnhxw/sv-gtm-skill/discussions)
- 想了解下一步：查看[Roadmap](ROADMAP.md)

如果它让你的GTM判断更完整，请Star；如果你不同意某个假设，请直接开Issue挑战它。专业反驳比礼貌点赞更有价值。

### 仓库结构

```text
sv-gtm-skill/
├── README.md
├── examples/
├── assets/
├── scripts/
├── sv-gtm/
    ├── SKILL.md
    ├── agents/openai.yaml
    └── references/
        ├── operating-system.md
        ├── marketing-growth.md
        ├── business-case.md
        ├── evidence-rules.md
        ├── agent-routing.md
        ├── schemas.md
        └── report-template.md
└── sv-gtm-business-case/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/sv-gtm-business-case-template.xlsx
    └── references/
        ├── input-schema.json
        ├── output-schema.json
        ├── model-calculations.md
        └── validation-and-decisions.md
```

### 隐私与公开版本

本仓库不包含公司专属资料、内部数据、真实产品案例、个人联系方式、私有链接或凭证。实际项目中的市场数据、价格、销量、成本、合规规则和决策阈值需要由使用者提供并验证。

---

## English

SV-GTM is not another prompt that produces a polished launch plan or generic marketing ideas.

It is an end-to-end Agent Skill for product commercialization. v2.2.1 ships a Chinese-first standalone Business Case Agent and a formula-driven 17-sheet Chinese Excel model for commercial finance work.

> **SV-GTM makes an AI agent calculate the business before recommending the launch.**

### What makes it different

- **End-to-end, not launch-only** — Start before product definition and continue after launch.
- **Business case is mandatory** — Forecasting, unit economics, contribution profit, channel economics, break-even, and sensitivity analysis sit at the center.
- **Marketing is a core operating chain** — Consumer Psychology, Brand Strategy, Content Strategy, and Growth Marketing work in sequence instead of producing disconnected reports.
- **Content has acceptance gates** — Stop, Stay, Believe, Want, and Act turn attention into an auditable system.
- **Growth closes the economics loop** — CAC, CVR, organic share, and media assumptions flow into the business case; affordable CAC and contribution profit flow back into budget decisions.
- **Economics shape the product** — Target ASP and contribution margin constrain CAC, channel cost, after-sales cost, BOM, and specifications.
- **Evidence-aware by design** — Facts, estimates, model outputs, strategic assumptions, and validation gaps stay separate.
- **Multi-agent ready** — Specialist roles, dependencies, review, and rework replace one overloaded agent.
- **Decision-oriented** — Every critical stage ends with Go, Conditional Go, Rework, Hold, or No-Go.
- **Built to learn after launch** — T+7/30/60/90/180 reviews reconnect actual performance to the original business case.

### Quick start

Install from Codex:

```text
$skill-installer install https://github.com/severnhxw/sv-gtm-skill/tree/main/sv-gtm
```

Restart Codex, then run:

```text
Use $sv-gtm to assess a $199 portable espresso maker for the US market.
Map purchase triggers, define the brand position and content territories,
design profitable growth, then build the forecast, unit economics,
break-even analysis, launch gates, and a gated decision.
Label every unsupported number as an assumption.
```

Install only the finance-focused Skill:

```text
$skill-installer install https://github.com/severnhxw/sv-gtm-skill/tree/main/sv-gtm-business-case
```

See the [side-by-side comparison](examples/gtm-prompt-vs-sv-gtm.md) or the full [synthetic demo](examples/portable-espresso-maker.md).

### Typical use cases

- Category-entry and product-opportunity assessment
- Product positioning and tier design
- Competitive intelligence and attack/defense strategy
- Consumer motivation, trigger, tension, and purchase-driver mapping
- Brand positioning, distinctive assets, and reason-to-believe design
- Content territories and Stop/Stay/Believe/Want/Act evaluation
- Demand creation/capture, media roles, creative diagnosis, and growth experiments
- 12-month sales and GMV forecasting
- Unit economics and contribution-margin modeling
- Channel-role and channel-profitability design
- Five launch gates and three commercial packages
- Pricing, launch, promotion, and repricing planning
- Multi-agent GTM orchestration
- Post-launch scale, optimize, hold, or exit decisions

### Contributing

Contributions do not have to be code. You can add a synthetic industry case, improve a schema, challenge a business assumption, strengthen evidence rules, or translate the documentation. Start with [CONTRIBUTING.md](CONTRIBUTING.md) or a [`good first issue`](https://github.com/severnhxw/sv-gtm-skill/labels/good%20first%20issue).

### Public-data policy

This repository intentionally includes no company-specific documents, confidential data, real product cases, private URLs, credentials, or personal contact information. Users remain responsible for validating live market data, financial assumptions, compliance requirements, and decision thresholds.

## License

MIT © svv. See [LICENSE](LICENSE).
