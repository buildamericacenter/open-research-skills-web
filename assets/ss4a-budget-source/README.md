# SS4A Budget Skill Package v2

This package is an agent-readable skill for preparing, generating, and reviewing FY26 Safe Streets and Roads for All (SS4A) budgets using the DOT required estimated budget templates and the FY26 NOFO cost categories.

Version 2 adds project-specific **Excel budget generation**. When a narrative is uploaded, the intended final output is a completed `.xlsx` budget workbook in the official DOT template format, plus a review memo and narrative-budget crosswalk.

## Package contents

- `SKILL.md` - main workflow for budget preparation, generation, and review.
- `templates/` - the two uploaded DOT estimated budget templates.
- `examples/` - completed Planning/Demo budget workbooks used as formatting and structure examples.
- `references/nofo_budget_rules.md` - distilled FY26 NOFO budget rules and page references.
- `references/template_maps.yml` - structure of the uploaded Excel templates, including section rows and formulas.
- `references/excel_output_contract.md` - rules for producing a completed `.xlsx` deliverable.
- `references/narrative_to_budget_generation_protocol.md` - how to convert narrative scope into budget rows.
- `references/planning_demo_budget_pattern.md` - pattern learned from completed Planning/Demo example workbooks.
- `schemas/budget_line.schema.json` - structured schema for extracting narrative scope into budget lines.
- `checklists/budget_review_checklist.md` - minimum compliance and quality-control checklist.
- `checklists/excel_generation_checklist.md` - final workbook QA checklist.
- `prompts/prepare_budget_prompt.md` - reusable prompt for preparing/reviewing a budget.
- `prompts/generate_complete_budget_from_narrative.md` - reusable prompt for producing a complete project-specific workbook.
- `prompts/review_budget_prompt.md` - reusable prompt for reviewing a budget.
- `outputs/budget_review_report_template.md` - standard review report format.
- `outputs/narrative_budget_crosswalk_template.md` - crosswalk template.
- `outputs/assumptions_log_template.md` - assumptions/missing-input log template.
- `tests/budget_generation_test_cases.md` - toy tests for checking whether the skill behaves correctly.
- `metadata.json` - package metadata and source files used.

## Intended use

Use this package when an SS4A applicant has a draft narrative, cost estimate, SF-424 values, or budget workbook and needs to:

1. Select the correct budget template.
2. Convert scope into NOFO-compliant activity categories.
3. Generate a completed Excel budget sheet.
4. Check Federal/match share and whole-dollar requirements.
5. Verify template formulas, subtotals, and totals.
6. Check consistency with SF-424 and Valid Eval key information.
7. Produce a clear list of required edits before submission.

## Important limitation

The package can create a complete assumption-based draft if a narrative provides scope but not costs. That draft should be treated as a planning-level workbook, not as a finance-certified budget or engineer’s estimate, until the applicant confirms quantities, unit costs, match sources, and procurement/engineering assumptions.
