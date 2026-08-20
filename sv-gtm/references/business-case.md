# Business Case｜经营财务门禁

## 1. 先定义口径

开始计算前确认时间、SKU、渠道、销量、GMV、GSV、收入、税、成本、费用、利润和Actual / Budget / Forecast口径。业务与财务口径不一致时双轨展示，禁止混算。

数据必须标记Actual、Budget、Forecast、Estimate、Assumption或Theoretical，并附来源与A–D可信度。D级假设不得单独支撑Go。

## 2. 固定经营链

```text
销量 → 价格 → GMV / GSV → Revenue → COGS → Product GP
→ Fulfillment → Net GP → A&P / Store OPEX → Store Profit
→ BU Controllable Expense → BU Controllable Profit
→ Break-even / Cash / Capital Efficiency → Decision
```

GMV不是收入，产品毛利不是最终利润。必须同时输出Total P&L、Unit Economics、金额和费率；费率必须明确分母。

## 3. 核心模型

- **销量桥**：订单－发货前取消＝发货；发货－发货后退货＝退后净销量。
- **收入桥**：MSRP金额－合同折扣－返利－品牌补贴－券/红包－退款－税＝最终确认收入。桥不平时输出 `MODEL WARNING: Revenue Bridge Not Closed`。
- **管理损益**：至少算到Store Profit和BU Controllable Profit。
- **三情景**：Conservative / Base / Stretch，至少联动销量、ASP、CAC、退货率、BOM和营销费率。
- **渠道经济**：同一SKU按渠道分别计算ASP、平台费、投流、达人、退货、物流、补贴和利润，明确规模、利润、心智与控量渠道。
- **倒推红线**：从目标ASP与目标BU利润倒推Target CAC、Break-even CAC、Floor ASP和Maximum Allowable BOM。
- **回本**：同时计算单台经营贡献为零的Operating Break-even，以及覆盖研发、模具、认证、首发内容和渠道投入的Project Break-even。
- **库存资金**：计算DOH、库存周转、资金占用与Cash Conversion Cycle；会计利润为正不代表现金安全。
- **敏感性**：至少测试ASP -5%/-10%、Volume -20%/-30%、BOM +5%/+10%、CAC +20%/+30%、退货率 +3/+5pct、平台费 +2pct、物流 +10%/+20%，并按BU利润影响排序。
- **上市后偏差**：Actual vs Budget必须拆成Volume / Price / Mix / Cost / Marketing / Return / Fulfillment Effect。

## 4. 最低输出

1. Executive Summary
2. Measurement Basis
3. Key Assumptions
4. 12个月Sales Forecast
5. Price & Revenue Waterfall
6. Management P&L
7. Unit Economics
8. Channel Economics
9. Sensitivity & Break-even
10. Business Decision Card

Decision Card必须给出：Go / Conditional Go / Rework / Hold / No-Go、年销量门槛、Floor ASP、Maximum BOM、Target CAC、Break-even CAC、最低Store Profit%、最低BU Profit%、Break-even Units与Month。

## 5. 校验与返工

输出前检查销量桥、收入桥、税、折扣/补贴/退款重复、成本与净销量、赠品、物流、平台费、达人佣金、广告、售后、分摊、状态混用、渠道/SKU加总和P&L闭环。

任何关键检查失败时先输出 `MODEL WARNING`，说明位置、影响、责任人和修复动作，不得给无条件Go。返工只退回对应模块：销量问题回Market/Channel，BOM问题回Product/Supply，CAC问题回Growth，价格问题回Pricing，收入桥问题回Finance/Channel。

## 6. 专业Skill

如已安装 `$sv-gtm-business-case`，优先由它完成深度经营财务模型、Excel与Decision Card，再由SV-GTM Orchestrator汇总到总报告。
