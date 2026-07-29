# Excel Output Contract

When the task is to generate an SS4A budget sheet, the final budget deliverable must be a completed `.xlsx` workbook using the official DOT template for the selected grant type.

## Workbook requirements

1. Use the correct source template:
   - Planning/Demo: `templates/SS4A-FY26-Planning-Demo-Estimated-Budget_Template.xlsx`
   - Implementation: `templates/SS4A-FY26-Implementation-Estimated-Budget_Template.xlsx`
2. Preserve the DOT template structure:
   - worksheet name
   - title row
   - column headers
   - section labels
   - subtotal rows
   - final total row
   - formatting and formulas
3. Do not replace the workbook with a plain text table.
4. Do not remove sections with zero costs. Leave unused sections visible with $0 totals.
5. Amounts must be numeric whole dollars, not text strings and not cents.
6. Column D must equal Column B + Column C for each cost-bearing line.
7. Column E must remain separate from total SS4A project cost.
8. Parent rows must equal the sum of their component rows.
9. Subtotals must equal the sum of relevant parent rows.
10. The final total row must equal the sum of section subtotals.
11. The workbook must contain no obvious formula errors.

## Preferred output bundle

- Completed budget workbook: `.xlsx`
- Budget review memo: `.md`, `.docx`, or text
- Narrative-budget crosswalk: `.md`, `.xlsx`, or table
- Assumptions/missing-input log: `.md`, `.xlsx`, or table

## Template-editing guardrails

- Insert rows only when the narrative requires more activities/components than the template provides.
- When inserting rows, copy formatting and formulas from an adjacent row of the same type.
- Recalculate parent, subtotal, and total formulas after row changes.
- If the task environment cannot safely preserve formulas, keep the original row structure and consolidate minor components rather than corrupting formulas.
