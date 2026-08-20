# Validation & Decisions｜校验与门禁

## 自动检查

- 销量桥闭合；GMV/GSV/收入未混用；税率与含税口径一致；
- 折扣、补贴、退款无重复；产品成本对应净销量；配件与赠品进入成本；
- 物流、平台费、达人佣金、广告、售后无重复；
- 分摊规则一致且Direct/Allocated可追溯；Actual/Budget/Forecast未混算；
- 渠道合计等于总盘；SKU合计等于品类；Revenue Bridge与P&L闭合；
- 单台 × 净销量与总量差异在容差内；贡献为负时未输出虚假回本；
- D级假设没有单独支撑Go。

## Warning格式

任何关键检查失败，在Executive Summary之前输出：

```text
MODEL WARNING
Check:
Location:
Observed:
Expected:
Impact:
Owner / Fix:
```

## 决策状态

- **Go**：模型闭合、核心输入可信、Base达标且Downside可承受。
- **Conditional Go**：商业逻辑成立，但需关闭明确条件。
- **Rework**：通过产品、价格、营销、渠道或供应局部调整可能重新成立。
- **Hold**：等待关键证据、结算、资源或外部条件。
- **No-Go**：在合理边界内仍无法满足利润、现金或风险底线。

## Human Gate

最终价格、量产数量、外部融资/大额现金占用、大额A&P、关键对外承诺、扩量和退出必须由人批准。

## 典型返工路由

- Maximum BOM低于可实现成本 → Product Strategy重构规格/组合。
- Current CAC高于Target但低于Break-even → Growth优化人群、素材、承接和自然流量。
- Current CAC高于Break-even → Hold投放；重算价格、渠道与产品。
- 某渠道GMV高但Store/BU Profit为负 → Channel控量、改价或改费用结构。
- Floor ASP高于消费者支付意愿 → Product/Pricing Rework或No-Go。
- 利润为正但CCC/现金占用不可承受 → Supply/Channel重谈MOQ、账期与库存。
