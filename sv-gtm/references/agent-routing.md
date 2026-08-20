# Multi-Agent Routing｜v2.2 多Agent路由规则

## 1. 默认架构
SV-GTM Orchestrator
├─ Market Intelligence Agent
├─ Consumer Insight Agent
├─ Consumer Psychology Agent
├─ Competition Intelligence Agent
├─ Internal Diagnosis Agent
├─ Brand Strategy Agent
├─ Product Strategy Agent
├─ Business Case Agent
├─ Content Strategy Agent
├─ Growth Marketing Agent
├─ Pricing Agent
├─ Timeline Agent
├─ Supply & Inventory Agent
├─ Channel Agent
├─ Risk & Evidence Agent
└─ Post-launch Review Agent

## 2. Orchestrator职责
只负责：
- 读取Brief
- 判断缺失信息
- 拆任务
- 建依赖
- 并行/串行调度
- 汇总状态
- 发起返工
- 汇总最终方案
- 触发Human Gate

不得：自己替代所有专业Agent完成全部分析。

## 3. 默认依赖
Market + Consumer Insight + Competition + Internal 可并行。

Consumer Psychology 读取：Consumer Insight + VOC/搜索/社媒/访谈证据。
Brand Strategy 读取：Consumer Psychology + Competition + Internal品牌资产。
Product Strategy 读取：Market + Consumer Insight + Consumer Psychology + Brand Strategy + Competition + Internal。
Business Case 读取：Product Strategy + Competition + Internal成本/供应链信息 + Growth Marketing的CAC/转化假设。
Pricing 读取：Business Case + Competition + Channel。
Timeline 读取：Product Strategy + Business Case + Supply。
Content Strategy 读取：Consumer Psychology + Brand Strategy + Product Strategy + Competition + Pricing。
Growth Marketing 读取：Content Strategy + Consumer Psychology + Pricing + Channel + Business Case。
Channel 读取：Market + Consumer Insight + Business Case + Pricing。
Risk & Evidence 读取所有关键模块。
Post-launch Review 读取真实上市数据与原Business Case。

营销链必须按以下顺序闭环：

```text
Consumer Insight -> Consumer Psychology -> Brand Strategy
-> Product Strategy兑现 -> Content Strategy -> Growth Marketing
-> Business Case利润校验 -> Growth Marketing调预算/素材/承接
```

可并行边界：Brand Strategy完成后，Product Strategy和初版Content Territory可并行；产品RTB未确认前，内容只能标记为草案。Content Strategy与Channel可并行设计，但Growth Marketing必须等待价格、渠道经济和贡献利润阈值。

## 4. 返工规则
- Business Case不成立 -> 回Product Strategy / Pricing / Channel局部返工。
- CAC、CVR或媒介成本使贡献利润不成立 -> 回Growth Marketing调整人群、媒介、素材、Offer或预算；仍不成立再回Pricing / Product Strategy。
- 证据不足 -> 回对应研究Agent补证据，不允许Orchestrator脑补。
- 动机只有泛化需求、没有Trigger或支付原因 -> 回Consumer Psychology。
- 定位使用“年轻、高端、科技感、品质生活”等无取舍词汇，或无Enemy/RTB -> 回Brand Strategy。
- 内容未通过Stop / Stay / Believe / Want / Act，或只列随机选题 -> 回Content Strategy。
- 媒介计划无渠道角色、加码条件、利润阈值或实验设计 -> 回Growth Marketing。
- 营销承诺超产品能力 -> 回Brand Strategy + Content Strategy + Product Strategy。
- 上市时间与供货冲突 -> 回Timeline + Supply。
- 定价与新老品冲突 -> 回Pricing + Product Strategy。

## 5. 营销验收门禁

| 模块 | 最低验收条件 | 不通过动作 |
|---|---|---|
| Consumer Psychology | 五层动机、Trigger、阻碍、关注到购买驱动链均有证据状态 | Rework Psychology |
| Brand Strategy | 单一承诺、有取舍的Enemy与Tension、RTB可被产品兑现、Distinctive Assets可执行 | Rework Brand/Product |
| Content Strategy | 有长期母题；每个方向含Audience/Hook/Tension/Proof/Platform/CTA/KPI并过五Gate | Rework Content |
| Growth Marketing | 四层漏斗、Media Role Matrix、双账户、实验、加减码阈值、利润约束完整 | Rework Growth/Business Case |

## 6. Human Gate
以下必须人工确认：
- 最终上市日期
- 最终定价
- 量产Go
- 大额投放/资源投入
- 最终品牌承诺与高风险对外表达
- 对外高风险承诺
- 打爆/扩量
- 项目退出
