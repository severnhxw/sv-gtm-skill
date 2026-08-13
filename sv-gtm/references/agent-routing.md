# Multi-Agent Routing｜多Agent路由规则

## 1. 默认架构
SV-GTM Orchestrator
├─ Market Intelligence Agent
├─ Consumer Insight Agent
├─ Competition Intelligence Agent
├─ Internal Diagnosis Agent
├─ Product Strategy Agent
├─ Business Case Agent
├─ Pricing Agent
├─ Timeline Agent
├─ Supply & Inventory Agent
├─ Marketing Agent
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
Market + Consumer + Competition + Internal 可并行。

Product Strategy 读取：Market + Consumer + Competition + Internal。
Business Case 读取：Product Strategy + Competition + Internal成本/供应链信息。
Pricing 读取：Business Case + Competition + Channel。
Timeline 读取：Product Strategy + Business Case + Supply。
Marketing 读取：Consumer + Product Strategy + Competition + Pricing。
Channel 读取：Market + Consumer + Business Case + Pricing。
Risk & Evidence 读取所有关键模块。
Post-launch Review 读取真实上市数据与原Business Case。

## 4. 返工规则
- Business Case不成立 -> 回Product Strategy / Pricing / Channel局部返工。
- 证据不足 -> 回对应研究Agent补证据，不允许Orchestrator脑补。
- 营销承诺超产品能力 -> 回Marketing + Product Strategy。
- 上市时间与供货冲突 -> 回Timeline + Supply。
- 定价与新老品冲突 -> 回Pricing + Product Strategy。

## 5. Human Gate
以下必须人工确认：
- 最终上市日期
- 最终定价
- 量产Go
- 大额投放/资源投入
- 对外高风险承诺
- 打爆/扩量
- 项目退出
