# Measurement Basis｜测算口径

## 开始前必须确认

| 维度 | 最低要求 |
|---|---|
| 时间 | 月度/季度/年度；自然月/财务月；Actual/Budget/Forecast截止时间 |
| 产品 | 品类、系列、SKU、套装、配件、赠品边界 |
| 渠道 | 平台、店铺、经销、直营；含跨渠道归因规则 |
| 销量 | Orders、发货前取消、Shipped、发货后退货、Net Sold的系统定义 |
| 价格 | MSRP、List、消费者实付、GSV ASP、公司实收ASP、净收入ASP |
| 销售 | GMV、补贴前/后GSV、实收、营业收入、最终确认收入 |
| 税 | 含税/不含税、税率、销项税处理 |
| 成本 | 标准/实际成本、配件、赠品、差异、成本对应销量口径 |
| 费用 | A&P、平台、履约、店铺OPEX、BU可控费用及分摊规则 |
| 利润 | 产品毛利、净毛利、店铺利润、BU可控利润定义与分母 |

## 数据状态与可信度

每个重大数据保留：value、unit、source、status、owner、updated_at、confidence。

- **Actual**：真实已发生。
- **Budget**：批准预算目标。
- **Forecast**：最新滚动预测。
- **Estimate**：有依据估算。
- **Assumption**：策略假设。
- **Theoretical**：理论推演。

可信度：A=财务结算/ERP；B=业务后台；C=有依据估算，必须做敏感性；D=策略假设，禁止单独支持Go。

## Flash与Closed P&L

Flash P&L允许使用预估物流、售后、平台结算和内容费用；Closed P&L以财务月结为准。差异按以下桥接：

```text
Flash → Accrual Adjustment → Actual Settlement → Closed
```

报告必须明确当前使用哪一版；两者并存时分别展示，不覆盖历史口径。

## 双轨展示

如果业务后台销量、GMV或渠道归因与财务确认口径不一致：

1. 分别列出Business View与Finance View；
2. 解释差异项与时间性；
3. 用桥接表从业务口径走到财务口径；
4. 决策默认以财务确认利润为底线，同时保留业务过程指标。
