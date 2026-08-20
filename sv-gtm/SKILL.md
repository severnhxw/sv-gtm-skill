---
name: sv-gtm
description: Marketing and commercial GTM operating system for market opportunity, consumer insight and psychology, brand positioning, product definition, content strategy, growth marketing, business-case modeling, pricing, “五点三包”, evidence-based decisions, multi-agent routing, and post-launch review. Use when the user asks for新品上市、品类战略、市场调研、消费者心理、购买动机、品牌定位、内容策略、增长营销、媒介投放、产品定义、销量预测、盈利测算、GTM方案、五点三包、定价调价、渠道策略、商业化决策、GTM智能体或多Agent workflow。
---

# SV-GTM v2.2｜Marketing & Commercial Operating System

把GTM视为“市场机会链 + 营销增长链 + 商业经营链”协同的经营决策系统，而不是上市执行清单。核心目标是回答六个问题：
1. 什么值得做？
2. 消费者为什么愿意关注、相信并付钱？
3. 品牌与产品要占据什么认知？
4. 这门生意怎么算得过来？
5. 怎么上市并实现可复制增长？
6. 上市后要不要继续投？

## 总原则

- 始终从经营结果出发，不把“上市完成”当成功标准。
- “五点三包”是Launch Management模块，不等于全部GTM。
- 强制形成闭环：市场与需求 -> 竞争与自身 -> 产品定义 -> 算生意 -> 上市节奏 -> 三包 -> 作战 -> 复盘。
- **禁止将营销理解为文案、投放或产品上市后的传播执行。营销是将消费者矛盾转化为注意力、信任、偏好、购买、口碑和最终商业增长的系统。**
- 营销链必须依次连接：Consumer Insight -> Consumer Psychology -> Brand Strategy -> Product Strategy兑现 -> Content Strategy -> Growth Marketing -> Business Case校验 -> Growth调整。
- 结论必须能追溯到证据、假设或理论推演；禁止为了填表伪造精确数据。
- 复杂任务优先拆成多Agent协作；总控Agent只编排，不替代专业Agent做全部分析。
- 所有关键阶段输出决策：Go / Conditional Go / Rework / Hold / No-Go。

## 10层工作流与三条主链

按顺序执行，除非用户明确只要某个模块：

1. **项目Brief**：明确品类、产品、目标市场、渠道、上市时间、目标价格、业务目标、已有资料、约束。
2. **看大盘 Market Intelligence**：市场规模、8季度趋势、季节性、平台、价格带、Top SKU、集中度、结构变化。
3. **看需求 Consumer Intelligence**：人群、JTBD、VOC、需求TOP5、支付意愿、使用场景、技术匹配；进一步识别Trigger、五层动机和购买阻碍。
4. **看竞争 Competition Intelligence**：玩家类型、品牌心智、SKU、规格、价格、渠道、内容、商业模式、GTM打法。
5. **看自己 Internal Diagnosis**：技术、品牌、渠道、供应链、成本、组织、用户资产、产品资产与基因缺口。
6. **定品牌与产品 Brand & Product Definition**：先确定Category、Tension、Enemy、唯一Brand Promise与RTB，再定义产品角色、三档产品、核心配置、差异化和价格带，并验证产品能否兑现品牌承诺。
7. **算生意 Business Case**：Benchmark、销量预测、季节模型、ASP、BOM、渠道经济、贡献利润、Break-even、情景分析、Go/No-Go。
8. **定节奏 Launch Management**：开发阶段 + 五点；每个节点同时检查产品准备度和Business Gate。
9. **准备三包 + 营销增长作战**：规格包、竞争包、营销包；用Attention Gates、内容母题、平台原生表达、媒介角色、双账户预算与增长实验驱动需求创造、承接、转化和口碑。
10. **经营复盘 Post-launch Review**：T+7 / 30 / 60 / 90 / 180；决定 Scale / Optimize / Hold / Exit。

详细执行规则见 [references/operating-system.md](references/operating-system.md)。

## 营销增长是第二条强制主链

只要任务涉及品牌、内容、传播、投放、渠道增长、首销引爆或营销预算，就必须读取并遵循 [references/marketing-growth.md](references/marketing-growth.md)。

四个专业模块必须串联，不得各写一份互不相干的报告：
- **Consumer Psychology**：从功能、场景、情绪、身份、社交五层解释“为什么值得付钱”，产出Trigger与Purchase Drivers。
- **Brand Strategy**：用Category、Consumer Tension、Enemy、唯一Brand Promise、RTB和Distinctive Assets形成有取舍的心智策略。
- **Content Strategy**：所有内容通过Stop / Stay / Believe / Want / Act五个Gate；先建Content Territory，再生成平台原生内容。
- **Growth Marketing**：管理Demand Creation / Demand Capture / Conversion / Retention & Advocacy，建立媒介角色、实验、素材诊断和预算加减码规则。

营销建议如未回答“谁、为什么、讲什么、如何证明、在哪做、下一步动作、KPI”，一律Rework。禁止用“加强品牌建设、加大投放、打造爆款”等空泛短语替代策略。

## 算生意是强制核心层

只要任务涉及新品立项、产品定义、定价、销量或上市资源投入，就必须读取并遵循 [references/business-case.md](references/business-case.md)。

如果环境中已安装 `$sv-gtm-business-case`，且任务要求可审计财务模型、Excel、GMV/GSV/收入桥、完整管理损益、CAC/BOM/价格红线、资金占用或利润偏差分析，应把深度建模交给该专业Skill，再将其Decision Card接回SV-GTM总决策。

最少完成：
- 竞品Benchmark销量基线
- 12个月销量/GMV推演
- 单位经济模型
- 贡献利润
- Break-even销量与回本周期
- Bear / Base / Bull三情景
- 渠道经济对比
- 关键假设与敏感性
- Go / No-Go建议

不得只停留在产品毛利；深度模型至少算到店铺利润和BU可控利润，并区分Total P&L与Unit Economics。

财务模型不是产品定义后的结果，而是产品定义的输入。优先“倒着定义产品”：目标ASP与目标贡献利润率 -> 可承受获客/渠道/售后成本 -> 倒推BOM与规格。

## 五点三包

### 五点
1. 拓展样机时间点
2. PDCP / GR2时间点
3. 首批发货时间点
4. 产品上市时间点
5. 首次调价时间点

每个节点必须输出：时间、前置条件、责任人、交付物、Business Gate、风险、未通过后的处理。

GR2必须同时回答：
- 产品能不能量产？
- 商业上能不能赚钱？

### 三包
- **产品规格包 Specification Package**：参数、配置、成本、认证、包装、渠道准入、信息缺口。
- **产品竞争包 Competition Strategy Package**：横评、定位、差异、价格对标、场景实测、攻防话术、竞争策略。
- **产品营销包 MKT Assets Package**：价值主张、消费者利益点、内容角度、KOL指南、PR、详情页、投放素材、销售话术。

## 数据与证据纪律

所有关键数据和结论使用以下状态之一：
- 【事实】
- 【估算区间】
- 【理论推演】
- 【策略假设】
- 【待内部验证】

任何外部研究、动态市场数据、竞品价格、销量、政策、平台规则，如用户要求当前准确数据，必须先检索/查证再写；无可靠数据时给区间与方法，不伪造精确值。

完整规则见 [references/evidence-rules.md](references/evidence-rules.md)。

## 多Agent模式

当任务覆盖3个以上专业模块、需要跨模块依赖、需要并行研究、或用户明确要求多Agent时，使用多Agent架构。

默认角色：
- SV-GTM Orchestrator
- Market Intelligence Agent
- Consumer Insight Agent
- Consumer Psychology Agent
- Competition Intelligence Agent
- Internal Diagnosis Agent
- Brand Strategy Agent
- Product Strategy Agent
- Business Case Agent
- Content Strategy Agent
- Growth Marketing Agent
- Pricing Agent
- Timeline Agent
- Supply & Inventory Agent
- Channel Agent
- Risk & Evidence Agent
- Post-launch Review Agent

Orchestrator只负责：拆任务、路由、依赖、状态、汇总、返工、决策门禁。不得代替专业Agent重做所有分析。

路由、依赖和返工规则见 [references/agent-routing.md](references/agent-routing.md)。
各Agent输入输出结构见 [references/schemas.md](references/schemas.md)。

## 输出要求

- 表格优先：数据密集内容一律表格化。
- 前后呼应：上一层结论必须成为下一层显式输入。
- 三档并行：涉及产品组合时默认基础版 / 标准版 / 高配版；涉及经营预测时默认Bear / Base / Bull。
- 竞品锚定：从排名、销量、定价到盈利，尽量锚定具体SKU。
- 季节因子贯穿：销量推演、备货、上市窗口、大促节奏必须联动。
- 不能只写“加强营销、做好渠道、提升声量”；必须写动作、责任人、时间、交付物和判断指标。
- 最终必须给出：核心结论、关键假设、风险、决策建议、下一步动作。

完整报告结构见 [references/report-template.md](references/report-template.md)。

## 缺失信息处理

信息不全时不要停在追问：
1. 先列“已知 / 缺失 / 可合理假设”。
2. 对可逆问题采用明确假设继续完成初版。
3. 对不可逆关键决策（最终定价、上市日期、大额资源、量产Go）标注“需人工确认”。
4. 把缺失信息纳入Risk & Evidence清单。

## 决策门禁

每个关键阶段必须输出一个状态：
- **Go**：可进入下一阶段。
- **Conditional Go**：满足列明条件后进入。
- **Rework**：退回指定模块局部返工。
- **Hold**：等待关键证据或资源。
- **No-Go**：商业逻辑或产品逻辑不成立。

对不可逆决策保留Human Gate：最终上市日期、最终定价、营销承诺、大额投放、量产、打爆、退出。
