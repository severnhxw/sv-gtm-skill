# Agent Schemas｜输入输出结构

## Orchestrator Input
```json
{
  "product_name": "",
  "category": "",
  "target_market": "",
  "launch_date": "",
  "channels": [],
  "target_price": "",
  "business_goal": "",
  "competitors": [],
  "available_materials": [],
  "constraints": []
}
```

## Orchestrator Output
```json
{
  "project_id": "",
  "known": [],
  "missing": [],
  "assumptions": [],
  "agent_plan": [],
  "dependencies": [],
  "review_gates": []
}
```

## Market Intelligence Output
```json
{
  "market_size": {},
  "quarterly_trend": [],
  "seasonality": [],
  "platform_structure": [],
  "price_bands": [],
  "top_skus": [],
  "structural_conclusions": [],
  "evidence_status": []
}
```

## Consumer Insight Output
```json
{
  "personas": [],
  "jtbd": [],
  "top_needs": [],
  "payment_willingness": [],
  "pain_points": [],
  "product_opportunities": []
}
```

## Competition Output
```json
{
  "player_types": [],
  "benchmark_skus": [],
  "feature_matrix": [],
  "price_matrix": [],
  "gtm_patterns": [],
  "advantages": [],
  "weaknesses": [],
  "attack_strategy": [],
  "defense_strategy": []
}
```

## Product Strategy Output
```json
{
  "product_role": "",
  "target_user": "",
  "value_proposition": "",
  "tiers": [
    {"tier":"base","specs":{},"price_band":"","key_selling_points":[]},
    {"tier":"standard","specs":{},"price_band":"","key_selling_points":[]},
    {"tier":"premium","specs":{},"price_band":"","key_selling_points":[]}
  ]
}
```

## Business Case Output
```json
{
  "benchmarks": [],
  "scenarios": ["bear","base","bull"],
  "monthly_forecast": [],
  "unit_economics": {},
  "channel_economics": [],
  "break_even": {},
  "sensitivity": [],
  "decision": "Go|Conditional Go|Rework|Hold|No-Go",
  "conditions": []
}
```

## Timeline Output
```json
{
  "development_stages": [],
  "five_points": [
    {"point":"","date":"","preconditions":[],"owner":"","deliverables":[],"business_gate":[],"risks":[]}
  ]
}
```

## Risk & Evidence Output
```json
{
  "risk_level": "high|medium|low",
  "critical_conflicts": [],
  "missing_evidence": [],
  "revision_requests": [],
  "go_no_go_recommendation": ""
}
```
