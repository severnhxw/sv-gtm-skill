# SV-GTM — The Business-First GTM Skill for AI Agents

**Turn Codex into a product commercialization team: market intelligence → product definition → unit economics → launch gates → Go/No-Go → post-launch review.**

> 中文：让 AI 不只会写上市方案，还会判断产品值不值得做、能不能赚钱。

[![Release](https://img.shields.io/github/v/release/severnhxw/sv-gtm-skill)](https://github.com/severnhxw/sv-gtm-skill/releases)
[![License](https://img.shields.io/github/license/severnhxw/sv-gtm-skill)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/severnhxw/sv-gtm-skill?style=social)](https://github.com/severnhxw/sv-gtm-skill/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/severnhxw/sv-gtm-skill?style=social)](https://github.com/severnhxw/sv-gtm-skill/forks)

[中文](#中文介绍) · [English](#english) · [3-minute demo](examples/portable-espresso-maker.md) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md)

![SV-GTM decision card](assets/decision-card.svg)

## 中文介绍

SV-GTM 不是一个“帮你写上市方案”的普通 Prompt。

它是一套面向新品商业化的端到端 Agent Skill：先判断市场和需求，再定义产品与竞争策略；强制计算销量、单台经济性、渠道利润和回本点；最后把结论转成上市节奏、营销作战、决策门禁和上市后复盘。

> **不只是把产品做出来、推上市，而是判断什么值得做，并把产品做成一门算得过来的生意。**

### 30秒看懂它的不同

| 普通GTM Prompt | SV-GTM |
|---|---|
| 输出市场与营销建议 | 输出完整商业化决策链 |
| 先定义产品，再看赚不赚钱 | 从目标ASP与贡献利润倒推BOM和规格 |
| 不确定数字也可能写得很精确 | 强制标记事实、估算、推演、假设和待验证 |
| 一个Agent包办全部工作 | 14个专业角色按依赖协作并独立审查 |
| 只给方案 | 给Go、Conditional Go、Rework、Hold或No-Go |
| 上市即结束 | T+7/30/60/90/180持续经营复盘 |

### 为什么值得使用

- **从机会到经营闭环**：覆盖市场、消费者、竞争、自身能力、产品定义、商业测算、上市和复盘。
- **强制“算生意”**：12个月销量、Unit Economics、渠道经济、贡献利润、Break-even和敏感性分析是核心层。
- **倒着定义产品**：从目标ASP与贡献利润反推可承受的获客、渠道、售后和BOM成本。
- **证据纪律**：明确区分事实、估算区间、理论推演、策略假设和待验证项。
- **多Agent原生设计**：内置Orchestrator、市场、消费者、竞争、产品、财务、定价、供应、渠道、营销、风险和复盘等角色。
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
请完成产品定义、12个月销量、单位经济性、Break-even、
五点三包和Go/No-Go建议。
未提供的数据必须标记为假设，不得虚构事实。
```

#### 方式二：手动安装

```bash
git clone https://github.com/severnhxw/sv-gtm-skill.git
mkdir -p ~/.codex/skills
cp -R sv-gtm-skill/sv-gtm ~/.codex/skills/sv-gtm
```

完整效果见[便携咖啡机合成案例](examples/portable-espresso-maker.md)。案例只用于展示框架，所有数字均为合成假设。

### 十层工作流

1. 项目Brief
2. Market Intelligence：看大盘
3. Consumer Intelligence：看需求
4. Competition Intelligence：看竞争
5. Internal Diagnosis：看自己
6. Product Definition：定产品
7. Business Case：算生意
8. Launch Management：定节奏与“五点”
9. 三包与GTM作战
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
└── sv-gtm/
    ├── SKILL.md
    ├── agents/openai.yaml
    └── references/
        ├── operating-system.md
        ├── business-case.md
        ├── evidence-rules.md
        ├── agent-routing.md
        ├── schemas.md
        └── report-template.md
```

### 隐私与公开版本

本仓库不包含公司专属资料、内部数据、真实产品案例、个人联系方式、私有链接或凭证。实际项目中的市场数据、价格、销量、成本、合规规则和决策阈值需要由使用者提供并验证。

---

## English

SV-GTM is not another prompt that produces a polished launch plan.

It is an end-to-end Agent Skill for product commercialization. It connects market intelligence, consumer needs, competitive strategy, internal capability, product definition, business-case modeling, launch execution, evidence governance, decision gates, multi-agent orchestration, and post-launch review.

> **SV-GTM makes an AI agent calculate the business before recommending the launch.**

### What makes it different

- **End-to-end, not launch-only** — Start before product definition and continue after launch.
- **Business case is mandatory** — Forecasting, unit economics, contribution profit, channel economics, break-even, and sensitivity analysis sit at the center.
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
Build a 12-month forecast, unit economics, channel economics,
break-even analysis, launch gates, and a gated decision.
Label every unsupported number as an assumption.
```

See the full [synthetic demo](examples/portable-espresso-maker.md).

### Typical use cases

- Category-entry and product-opportunity assessment
- Product positioning and tier design
- Competitive intelligence and attack/defense strategy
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
