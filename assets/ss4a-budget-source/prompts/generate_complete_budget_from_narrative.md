# Prompt: Generate Complete Project-Specific SS4A Budget Workbook from Narrative

Use the SS4A Budget Skill v2 to generate a complete project-specific budget workbook.

Inputs:
1. Project narrative/scope of work.
2. Grant type: Planning and Demonstration or Implementation.
3. Official SS4A budget template.
4. Federal request, match, total project cost, and other Federal funds if provided.
5. Match source and project period if provided.

Required outputs:
1. Completed SS4A budget `.xlsx` using the correct template.
2. Budget review memo.
3. Narrative-budget crosswalk.
4. Assumptions and missing-input log.

Generation rules:
- Preserve the DOT template formatting and formulas.
- Use whole dollars only.
- Maintain Federal share <= 80% and non-Federal match >= 20% unless a valid exception is documented.
- Put costs into the correct NOFO activity category.
- Every nonzero row must trace to narrative language, a cost estimate, or a clearly labeled assumption.
- If the narrative lacks exact dollar values but gives enough scope, create an assumption-based draft and clearly mark the assumptions.
- If the narrative lacks both scope and costs, create a $0 structured workbook and list missing inputs.
