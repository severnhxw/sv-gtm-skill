# JSON Schema字段中文对照

JSON字段名保持英文，是为了让智能体、程序接口和历史版本稳定兼容；业务展示必须使用下面的中文名称。

## 通用数据字段

| 字段 | 中文含义 |
|---|---|
| value | 数值 |
| unit | 单位 |
| source | 来源 |
| status | 数据状态 |
| owner | 负责人 |
| updated_at | 更新时间 |
| confidence | 可信度 |

数据状态：`actual`=实际、`budget`=预算、`forecast`=预测、`estimate`=估算、`assumption`=假设、`theoretical`=理论推演。

## 项目与口径

| 字段 | 中文含义 |
|---|---|
| project | 项目信息 |
| measurement_basis | 测算口径 |
| project_name | 项目名称 |
| category | 品类 |
| product_series | 产品系列 |
| launch_date | 上市日期 |
| market | 市场 |
| currency | 币种 |
| tax_rate | 税率 |

## 销量、价格与收入

| 字段 | 中文含义 |
|---|---|
| orders | 订单量 |
| pre_ship_cancel_qty | 发货前取消量 |
| shipped_qty | 发货量 |
| post_ship_return_qty | 发货后退货量 |
| net_sold_qty | 退后净销量 |
| steady_state_monthly_units | 稳态月销量 |
| consumer_paid_price | 消费者实付价 |
| gsv_asp | 销售总额均价 |
| net_revenue_asp | 净收入均价 |
| contract_discount | 合同折扣 |
| brand_subsidy | 品牌补贴 |

## 经营结果与决策

| 字段 | 中文含义 |
|---|---|
| management_pnl | 管理损益 |
| unit_economics | 单台经济 |
| channel_economics | 渠道经济 |
| working_capital | 营运资金 |
| variance_bridge | 利润偏差桥 |
| model_checks | 模型校验 |
| decision_card | 经营决策卡 |
| floor_asp | 最低安全均价 |
| maximum_bom | 最高允许物料成本 |
| target_cac | 目标获客成本 |
| break_even_cac | 盈亏平衡获客成本 |
| break_even_units | 项目回本销量 |
| break_even_month | 预计回本月份 |
| human_gates | 人工审批项 |
