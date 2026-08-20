# Model Calculations｜计算顺序与公式

## 销量桥与预测

```text
Net Sold Qty = Orders - Pre-ship Cancel Qty - Post-ship Return Qty
Monthly Units = Steady-state Units × Brand × Product × Channel × Price × Season × Launch × Promotion
```

如公司系统把退货、换货或跨期退款另行处理，以正式口径为准，并在Checks建立桥接。三情景至少调整销量、ASP、CAC、退货率、BOM和营销费率。

## 价格与收入桥

```text
MSRP Amount
- Contract Discount - Rebate - Brand Subsidy - Coupon/Promotion
= Consumer Paid Amount
- Refund
= GSV
- VAT / Revenue Deductions
= Operating Revenue
+ Accessory / Other Revenue
= Final Recognized Revenue
```

桥不平时输出 `MODEL WARNING: Revenue Bridge Not Closed`。

## 利润瀑布

```text
Product Gross Profit = Revenue - Direct Product Cost
Net Gross Profit = Product Gross Profit - Fulfillment
Store Profit = Net Gross Profit - Direct A&P - Store Operating Expense
BU Controllable Profit = Store Profit - BU Controllable Expense
```

每一层同时输出Total、%Revenue和Per Net Sold Unit。费率必须在标题或脚注写明分母。

## Unit Economics

按SKU × Channel计算：Net Revenue/Unit - Main Product Cost - Accessory/Gift - Fulfillment - Platform - Marketing/CAC - After-sales = Store Profit/Unit；再扣BU可控费用/Unit得到BU Profit/Unit。

## CAC

必须明确分母是订单、用户还是净成交用户。

```text
Current CAC = Performance Spend / Selected Acquisition Denominator
Break-even CAC = Pre-ad Contribution / Acquired Customer
Target CAC = Pre-ad Contribution - Required Target Profit
Safety Margin = Target CAC - Current CAC
```

Current < Target可考虑Scale；Target < Current < Break-even为Optimize；Current ≥ Break-even为Hold/Rework。

## 价格与BOM红线

```text
Floor ASP = Tax + Refund + Product Cost + Channel + Fulfillment + CAC + After-sales + Required Profit
Maximum Allowable BOM = Net Revenue - Target Profit - Non-product Costs
```

Non-product Costs包含渠道、履约、营销、售后和运营。输出Full/Promo/Floor Price、Target ASP、Target BU Profit、Max CAC、Max Fulfillment、Max Channel Cost和Maximum BOM。

## 回本

- **Operating Break-even**：单台经营贡献为0的价格/CAC/销量边界。
- **Project Break-even**：累计贡献利润覆盖研发、模具、工业设计、认证、首发内容、品牌投入和渠道进场等固定投入。

```text
Project Break-even Units = Fixed Investment / Positive Unit Contribution
Break-even Month = First Month Where Cumulative Contribution ≥ Fixed Investment
```

单台贡献不为正时不得输出伪回本月份，直接标记Not Achievable。

## 库存与资金

至少计算Inventory、DOH、Inventory Turnover、Cash Occupied和Cash Conversion Cycle：`CCC = Inventory Days + Receivable Days - Payable Days`。会计利润为正不代表现金流安全。

## 敏感性

最低测试：ASP -5%/-10%；Volume -20%/-30%；BOM +5%/+10%；CAC +20%/+30%；Return +3pct/+5pct；Platform Fee +2pct；Logistics +10%/+20%。每项必须重算底层BU利润，并按影响排序。

## 利润偏差桥

对已上市产品把Actual Profit vs Budget Profit拆为Volume、Price、Mix、Cost、Marketing、Return和Fulfillment Effect。所有效应加总必须回到总利润差异；无法拆分的残差单列。
