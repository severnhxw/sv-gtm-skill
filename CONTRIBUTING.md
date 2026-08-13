# Contributing to SV-GTM

Thank you for helping make AI-assisted GTM decisions more rigorous, evidence-aware, and commercially grounded.

## Ways to contribute

You do not need to write code. Useful contributions include:

- A synthetic industry case with clearly labeled assumptions.
- An improvement to an Agent input/output schema.
- A missing cost, risk, or sensitivity in the Business Case.
- A challenge to a claim or decision rule.
- Documentation, translation, or installation improvements.
- A privacy, evidence-quality, or hallucination-control improvement.

## Before opening a pull request

1. Open an issue for material workflow or schema changes.
2. Use synthetic data unless you have explicit permission to publish the source data.
3. Remove company names, private URLs, credentials, personal information, and internal thresholds.
4. Label important numbers as fact, estimate, model output, strategic assumption, or to validate.
5. Run validation:

```bash
python3 scripts/validate_repository.py
```

## Contribution requirements

- Keep `sv-gtm/SKILL.md` concise and procedural.
- Put detailed domain material in `sv-gtm/references/`.
- Put user-facing repository documentation at the repository root, not inside the skill folder.
- Do not remove Human Gates for pricing, production, launch, material spending, or exit decisions.
- Do not claim live market facts without a verifiable source and date.
- Use imperative language in Skill instructions.
- Update `CHANGELOG.md` for user-visible changes.

## Pull request process

1. Fork the repository and create a focused branch.
2. Make one logically coherent change.
3. Add or update a synthetic example when behavior changes.
4. Run the validation script.
5. Complete the pull request checklist.
6. Respond to review feedback; maintainers may request evidence or a narrower scope.

## Review priorities

Pull requests are evaluated on:

1. Decision usefulness.
2. Evidence quality.
3. Financial and operational consistency.
4. Privacy safety.
5. Compatibility with the existing workflow and schemas.
6. Clarity and context efficiency.

## Recognition

Merged contributors are credited in Git history and release notes. Substantial case, schema, or methodology contributors may be invited to review related future changes.
