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

## Consumer Psychology Output
```json
{
  "motivation_map": [
    {
      "audience": "",
      "trigger": "",
      "functional_need": "",
      "scenario_need": "",
      "emotional_need": "",
      "identity_need": "",
      "social_need": "",
      "purchase_barrier": "",
      "evidence_status": "fact|estimate|inference|hypothesis|needs_validation"
    }
  ],
  "purchase_drivers": {
    "attention": [],
    "interest": [],
    "search": [],
    "belief": [],
    "purchase": []
  },
  "priority_tensions": []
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

## Brand Strategy Output
```json
{
  "category": "",
  "target": "",
  "consumer_tension": "",
  "enemy": "",
  "brand_promise": "",
  "reasons_to_believe": {
    "technology": [],
    "product": [],
    "expert": [],
    "user": [],
    "social_proof": []
  },
  "distinctive_assets": [],
  "mental_availability": [],
  "positioning_line": "",
  "consumer_mind_line": "",
  "competitive_definition_line": "",
  "product_fulfillment_checks": []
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

## Content Strategy Output
```json
{
  "content_territories": [
    {
      "territory": "",
      "strategic_role": "",
      "brand_asset_built": "",
      "directions": [
        {
          "audience": "",
          "trigger": "",
          "hook": "",
          "tension": "",
          "message": "",
          "proof": [],
          "format": "",
          "platform": "",
          "cta": "",
          "kpi": [],
          "attention_gates": {
            "stop": "pass|rework",
            "stay": "pass|rework",
            "believe": "pass|rework",
            "want": "pass|rework",
            "act": "pass|rework"
          }
        }
      ]
    }
  ]
}
```

## Growth Marketing Output
```json
{
  "growth_model": {
    "demand_creation": [],
    "demand_capture": [],
    "conversion": [],
    "retention_advocacy": []
  },
  "media_role_matrix": [
    {
      "channel": "",
      "role": "",
      "audience": "",
      "content": "",
      "funnel_stage": "",
      "kpis": [],
      "budget": "",
      "scale_condition": "",
      "stop_condition": ""
    }
  ],
  "accounts": {
    "demand_creation": {"budget":"","kpis":[],"review_window":""},
    "demand_capture": {"budget":"","kpis":[],"review_window":""}
  },
  "experiments": [],
  "creative_diagnosis": [],
  "economics_inputs": {
    "cpm": "",
    "ctr": "",
    "cvr": "",
    "cac": "",
    "organic_share": "",
    "repeat_rate": ""
  },
  "affordable_cac": "",
  "contribution_profit_guardrail": "",
  "decision": "scale|optimize|hold|stop"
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
