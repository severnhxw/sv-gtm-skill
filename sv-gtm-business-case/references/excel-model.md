# Excel Model｜工作簿结构

模板包含README、Assumption、Volume Forecast、Price Waterfall、Revenue、COGS、Fulfillment、Marketing、Store OPEX、BU Expense、Management P&L、Unit Economics、CAC & Pricing、Working Capital、Sensitivity、Variance、Checks。

## 维护规则

- 蓝字/浅黄底为可编辑输入；黑字为公式；绿字为同工作簿跨表引用。
- 关键假设只放Assumption；计算区不得埋硬编码。
- 月度模型保持同一时间轴；Actual/Budget/Forecast用状态列和视觉边界区分。
- 所有金额使用统一币种与含税口径。
- 新增SKU/渠道时复制完整行组，并验证SKU、渠道和总盘汇总。
- 每次修改后检查Checks、Revenue Bridge、P&L、单台×销量与回本。
