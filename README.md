# SV-GTM Skill

**An evidence-driven GTM operating system that helps AI agents decide what to build, whether the business works, how to launch, and when to scale—or stop.**

[中文](#中文介绍) · [English](#english)

Author: **svv**

## 中文介绍

SV-GTM 不是一个“帮你写上市方案”的普通 Skill。

它把新品商业化从一张执行清单，升级为一套端到端经营决策系统：先判断市场和需求，再定义产品与竞争策略；强制计算销量、单台经济性、渠道利润和回本点；最后把结论转成上市节奏、营销作战、决策门禁和上市后复盘。

一句话概括：

> **不只是把产品做出来、推上市，而是判断什么值得做，并把产品做成一门算得过来的生意。**

### 为什么它很强

- **从机会到经营闭环**：覆盖市场、消费者、竞争、自身能力、产品定义、商业测算、上市和复盘，而非只做 Launch Plan。
- **强制“算生意”**：销量预测、12个月推演、Unit Economics、渠道经济、贡献利润、Break-even 和敏感性分析是核心层，不是可选附件。
- **倒着定义产品**：从目标 ASP 与贡献利润反推可承受的渠道、获客、售后和 BOM 成本，让盈利约束进入产品定义阶段。
- **证据纪律**：明确区分事实、估算区间、理论推演、策略假设和待验证项，避免用“看起来很精确”的数字制造确定性。
- **多 Agent 原生设计**：内置 Orchestrator、市场、消费者、竞争、产品、Business Case、定价、供应、渠道、营销、风险和复盘等角色及依赖关系。
- **可局部返工**：Business Case 不成立就退回产品、定价或渠道模块，不必推倒整份方案重来。
- **真正的决策门禁**：每个关键阶段必须输出 Go、Conditional Go、Rework、Hold 或 No-Go，并保留 Human Gate。
- **上市后仍然工作**：通过 T+7 / 30 / 60 / 90 / 180 复盘，持续决定 Scale、Optimize、Hold 或 Exit。

### 能解决什么问题

- 这个品类和价格带值不值得进入？
- 用户真正愿意为什么付钱？
- 应该做基础版、标准版还是高配版？
- 新品一年能卖多少，哪些假设最脆弱？
- 每卖一台到底赚多少，哪个渠道负责规模、哪个负责利润？
- 需要卖多少台才能回本？最差情况下会亏多少？
- 样机、量产、首发、上市和首次调价应该如何设 Gate？
- 多个专业 Agent 如何并行、交接、审查和局部返工？
- 上市后应该加码、优化、暂缓还是退出？

### 核心工作流

1. 项目 Brief
2. Market Intelligence：看大盘
3. Consumer Intelligence：看需求
4. Competition Intelligence：看竞争
5. Internal Diagnosis：看自己
6. Product Definition：定产品
7. Business Case：算生意
8. Launch Management：定节奏与“五点”
9. 三包与 GTM 作战
10. Post-launch Review：经营复盘

### 使用方式

把仓库中的 `sv-gtm/` 文件夹复制到 Codex Skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R sv-gtm ~/.codex/skills/sv-gtm
```

重新打开 Codex 后，可显式调用：

```text
Use $sv-gtm to evaluate a new product opportunity and produce a full GTM decision plan.
```

也可以直接用中文：

```text
使用 $sv-gtm 分析这个新品机会，完成市场、用户、竞争、产品定义、商业测算、五点三包和 Go/No-Go 建议。
```

### 仓库结构

```text
sv-gtm-skill/
├── README.md
└── sv-gtm/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    └── references/
        ├── operating-system.md
        ├── business-case.md
        ├── evidence-rules.md
        ├── agent-routing.md
        ├── schemas.md
        └── report-template.md
```

### 公开版本说明

本仓库是通用公开版本，不包含任何公司专属资料、内部数据、真实产品案例、个人联系方式、私有链接或凭证。实际项目中的市场数据、价格、销量、成本和组织阈值需要由使用者自行提供并验证。

---

## English

SV-GTM is not another prompt that produces a polished launch plan.

It is a reusable operating system for product commercialization. It connects market intelligence, consumer needs, competitive strategy, internal capability, product definition, business-case modeling, launch execution, evidence governance, decision gates, multi-agent orchestration, and post-launch review.

In one sentence:

> **SV-GTM helps an AI agent decide what is worth building, design a product whose economics can work, launch it with discipline, and keep investing only when the evidence supports it.**

### What makes it different

- **End-to-end, not launch-only** — It starts before product definition and continues after launch.
- **Business case is mandatory** — Forecasting, unit economics, contribution profit, channel economics, break-even, and sensitivity analysis sit at the center of the workflow.
- **Economics shape the product** — Target ASP and contribution margin constrain allowable CAC, channel cost, after-sales cost, BOM, and specifications.
- **Evidence-aware by design** — Facts, estimates, model outputs, strategic assumptions, and validation gaps are explicitly separated.
- **Multi-agent ready** — The skill defines specialist roles, dependencies, routing, review, and rework rules instead of relying on one overloaded agent.
- **Decision-oriented** — Every critical stage ends with Go, Conditional Go, Rework, Hold, or No-Go.
- **Built for learning after launch** — T+7 / 30 / 60 / 90 / 180 reviews connect actual performance back to the original business case.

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

### Quick start

Copy the `sv-gtm/` directory into your Codex Skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R sv-gtm ~/.codex/skills/sv-gtm
```

Then invoke it explicitly:

```text
Use $sv-gtm to assess this product opportunity, build a 12-month business case, and recommend Go, Conditional Go, Rework, Hold, or No-Go.
```

### Important note

This repository contains a generic public framework. It intentionally includes no company-specific documents, confidential data, real product cases, private URLs, credentials, or personal contact information. Users remain responsible for validating live market data, financial assumptions, compliance requirements, and decision thresholds.
