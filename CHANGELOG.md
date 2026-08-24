# Changelog

All notable changes to SV-GTM are documented here.

## [2.2.1] - 2026-08-24

### Added

- A Chinese-first version of the standalone operating-finance Skill, including a Chinese field glossary for the machine-readable schemas.
- A fully localized 17-sheet Excel model with Chinese sheet names, inputs, financial line items, formula explanations, checks, decision states, and instructions.

### Fixed

- Included management expense in BU controllable expense and allowed all downstream profit, CAC, price-floor, BOM, and break-even thresholds to recalculate correctly.
- Replaced English month labels and chart serial dates with readable `YYYY-MM` labels.
- Improved Chinese header widths and financial variance formatting.

## [2.2.0] - 2026-08-20

### Added

- A standalone `sv-gtm-business-case` Skill for operating-finance modeling and decision gates.
- Machine-readable input and output JSON Schemas covering project, scenarios, volume, pricing, revenue, cost, marketing, channel, BU expense, working capital, data quality, warnings, thresholds, sensitivity, and decisions.
- A formula-driven 17-sheet Excel model for assumptions, volume, price waterfall, revenue, COGS, fulfillment, marketing, store OPEX, BU expense, management P&L, unit economics, CAC and pricing, working capital, sensitivity, variance, and checks.
- Explicit model validation, `MODEL WARNING`, Human Gate, and targeted rework rules.

### Changed

- Reworked the repository first screen around the complete GTM system, business economics, 17-role architecture, and a three-minute path to value.
- Upgraded the core SV-GTM Business Case gate from a compact method note to a full operating-finance interface that calculates through Store Profit and BU Controllable Profit.

### Documentation

- Added a reproducible side-by-side synthetic comparison showing how a one-shot GTM recommendation differs from an evidence-backed SV-GTM operating decision.
- Added SVG and PNG versions of a shareable comparison visual for the README and external launch content.
- Added a dedicated issue form for evidence-backed challenges to synthetic assumptions, formulas, and decisions.

## [2.1.0] - 2026-08-13

### Added

- A second core operating chain for marketing growth alongside market opportunity and commercial economics.
- Four specialist agents: Consumer Psychology, Brand Strategy, Content Strategy, and Growth Marketing.
- Consumer Motivation Map, Trigger Moments, five-layer motivation analysis, and purchase-driver sequencing.
- Brand Positioning Canvas with Category, Tension, Enemy, Promise, RTB, distinctive assets, and mental availability.
- Stop / Stay / Believe / Want / Act content gates and reusable Content Territories.
- Four-layer growth model, Media Role Matrix, creative diagnostics, experiment rules, and weak-data decision labels.
- Demand Creation and Demand Capture accounts with separate metrics and review logic.
- A Marketing × Business Case loop connecting CAC, CVR, organic share, contribution profit, and budget limits.

### Changed

- Expanded the architecture from one generic Marketing Agent to 16 specialist agents plus one Orchestrator.
- Added marketing-specific schemas, acceptance criteria, and targeted rework routes.
- Updated the report structure, operating workflow, interface metadata, and bilingual README for v2.1.

## [1.0.0] - 2026-08-13

### Added

- End-to-end ten-layer product commercialization workflow.
- Mandatory business-case modeling with forecasting, unit economics, channel economics, break-even, and sensitivity analysis.
- Five launch gates and three commercial packages.
- Multi-agent routing, dependencies, schemas, review, and rework rules.
- Evidence labels and Human Gate decision controls.
- Bilingual project documentation and a privacy-safe synthetic demo.
- Community health files, contribution templates, validation workflow, and public roadmap.

[2.2.1]: https://github.com/severnhxw/sv-gtm-skill/releases/tag/v2.2.1
[2.2.0]: https://github.com/severnhxw/sv-gtm-skill/releases/tag/v2.2.0
[2.1.0]: https://github.com/severnhxw/sv-gtm-skill/releases/tag/v2.1.0
[1.0.0]: https://github.com/severnhxw/sv-gtm-skill/releases/tag/v1.0.0
