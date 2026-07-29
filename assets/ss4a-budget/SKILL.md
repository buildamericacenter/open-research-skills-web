---
name: ss4a-budget
description: Prepare, generate, and review FY26 Safe Streets and Roads for All (SS4A) project budgets using the required DOT estimated budget templates, NOFO cost categories, match rules, narrative-budget crosswalks, and completed-workbook output requirements.
---

# SS4A Budget Preparation, Generation, and Review Skill

## Purpose
Use this skill when an SS4A applicant needs to prepare, generate, revise, or review an FY26 Safe Streets and Roads for All budget. The skill converts a project-specific narrative, scope of work, cost estimate, or draft workbook into the required DOT Excel estimated budget template, checks NOFO compliance, and returns a completed workbook plus a review memo.

This version is optimized for **project-specific budget generation**: when a narrative is supplied, the final deliverable should be a completed `.xlsx` budget sheet in the DOT template format, not only a text table.

## Core deliverables
For budget-generation tasks, return all applicable outputs:

1. **Completed Excel budget workbook** using the correct SS4A template.
2. **Budget review memo** identifying PASS/WARN/FAIL issues.
3. **Narrative-budget crosswalk** linking each budget line to scope language, deliverables, and assumptions.
4. **Assumptions and missing-input log** for any cost, match, schedule, or eligibility item not explicitly supported by the narrative.

Do not present a text table as the final budget when the user has requested a budget sheet or when an official Excel template is available.

## Required inputs
Use the available project materials first. Ask for missing data only when it prevents a defensible budget from being generated.

Minimum inputs:

1. Grant type: `Planning and Demonstration` or `Implementation`.
2. Official DOT estimated budget template for the selected grant type.
3. Project-specific narrative, scope of work, draft budget, cost estimate, or notes.
4. Requested SS4A Federal amount, non-Federal match, and total SS4A project cost, if available.
5. Match source: local cash, in-kind, partner contribution, or approved exception.
6. Other Federal funds, if any.
7. Project period and schedule, if available.
8. SF-424/Valid Eval funding values, if available.

Additional inputs for Implementation:

- Action Plan project/strategy references.
- Project locations/corridors/intersections.
- Whether each cost belongs to `(A) supplemental planning/demonstration`, `(B) planning/design/development`, or `(C) carrying out projects and strategies`.
- Readiness items: NEPA, permits, approvals, right-of-way, utilities, procurement, construction schedule.

Additional inputs for Demonstration/Pilot activities:

- Pilot location if known.
- Start/end dates or trial period.
- Temporary materials/equipment.
- Data-collection and before/after evaluation method.
- How the pilot will inform or update the Action Plan.

## Evidence and assumption policy

### When narrative contains explicit costs
Use the stated amounts. Do not override them unless they violate arithmetic, template, match, or eligibility rules.

### When total project cost is known but line-item costs are not
Generate a complete draft budget by allocating the known total across narrative-supported activities. Label every allocation as an assumption in the crosswalk and assumptions log. Keep the total, Federal request, and match exactly consistent with the user-provided totals unless the totals violate NOFO rules.

### When Federal request and match are missing but scope is adequate
Generate a **draft estimate** only if the user requested generation or estimation. Use whole-dollar planning-level assumptions, document each assumption, and compute Federal/match using the default maximum 80% SS4A Federal share and minimum 20% non-Federal match unless the narrative specifies a different compliant share.

### When scope is too vague to estimate
Create the workbook structure with `TBD` labels in the activity names and $0 values, then list the specific missing inputs needed to complete the budget. Do not fabricate quantities, unit costs, or match sources.

### Do not disguise assumptions as certified estimates
Never imply that an assumption-based budget is an engineer’s estimate, finance-certified budget, procurement quote, or final applicant-approved budget.

## Source rules to apply
Apply these rules before writing or approving the budget:

- Federal SS4A share may not exceed 80% of total eligible SS4A project cost. Non-Federal match must be at least 20% of total eligible SS4A project cost. Equivalent formula: minimum match = Federal request / 4.
- Match may be cash or in-kind if it complies with 2 CFR 200.306, is documented during the period of performance, and supports eligible SS4A activities.
- Use whole dollars only. No cents.
- Keep `Other Federal Funds` separate from `Total SS4A Project Cost`. Total SS4A Project Cost is the sum of SS4A Federal Request and SS4A Non-Federal Match.
- Do not include previously incurred expenses or costs incurred before award/obligation.
- The budget must be consistent with SF-424 Federal request, non-Federal share, and total project cost. If SS4A Federal funding amounts differ across application materials, the SF-424 amount controls.
- Do not change protected formulas or gray subtotal/total cells in the DOT template. If adding/removing rows, update all affected formulas and re-check subtotals/totals.
- Every nonzero budget line must be traceable to the narrative/scope, an eligible activity, a deliverable/milestone, a cost basis, and a funding source.

## Grant-type decision logic

### Planning and Demonstration Grant
Use `templates/SS4A-FY26-Planning-Demo-Estimated-Budget_Template.xlsx` when the application requests any combination of:

1. Developing a new Action Plan or updating an Action Plan.
2. Supplemental planning to support or enhance an Action Plan.
3. Demonstration/pilot activities that inform the development or update of an Action Plan.

Populate the three template sections only as applicable:

- `New or Updated Action Plan`
- `Supplemental Planning Activities`
- `Demonstration and Pilot Activities`

Typical Planning/Demo line-item placement:

- Action Plan management, leadership commitment, committee support, safety analysis, HIN, stakeholder engagement, policy/process review, strategy/project prioritization, and progress reporting -> `New or Updated Action Plan`.
- Road safety audits, topical safety plans, follow-up data collection, progress reporting, action plan consolidation, additional stakeholder engagement, and roadway safety planning -> `Supplemental Planning Activities`.
- Temporary quick-builds, speed feedback signs, temporary traffic calming, pilot outreach, pilot data collection, before/after studies, and pilot evaluation -> `Demonstration and Pilot Activities`.

### Implementation Grant
Use `templates/SS4A-FY26-Implementation-Estimated-Budget_Template.xlsx` when the application implements projects/strategies identified in an Action Plan. The budget must distinguish:

- `(A) Supplemental Action Plan Activities`, if bundled into the Implementation request.
- `(B) Planning, Design, and Development Activities`, such as project-level planning, NEPA, permits, approvals, and construction design for Action Plan projects/strategies.
- `(C) Carrying Out Projects and Strategies`, such as infrastructure, behavioral, operational, technology, public safety infrastructure, or post-crash care activities identified in the Action Plan.

Implementation Grant budgets must include a nonzero `(C)` carrying-out-projects-and-strategies component unless the applicant is explicitly accepting only supplemental planning/demonstration funding.

## Budget generation workflow

### 1. Parse the narrative/scope
Extract each proposed activity into a working inventory with these fields:

- Activity name
- Grant activity category
- Location/project/corridor/intersection, if applicable
- Relevant safety problem
- Action Plan project/strategy reference, if Implementation
- Deliverable or milestone
- Cost basis: quantity, unit, unit cost, labor hours/rate, vendor quote, engineering estimate, lump-sum allocation, or assumption
- Requested SS4A Federal amount
- Non-Federal match amount and source
- Other Federal funds amount and source
- Timing: before award, within period of performance, or unknown
- Eligibility notes and assumptions
- Narrative citation or source excerpt, if available

### 2. Choose the correct template
Select the template based on grant type, not on which file happens to be uploaded first. If the narrative conflicts with the selected grant type, flag the inconsistency before finalizing.

### 3. Convert scope into budget lines
Use parent activity rows for major activities, projects, locations, or pilots. Use indented component rows for detailed cost elements. Do not bury major cost elements in a single unexplained lump sum.

For Planning/Demo:

- Action Plan development/update costs go in `New or Updated Action Plan`.
- Supplemental planning costs go in `Supplemental Planning Activities`.
- Temporary pilots, quick-builds, data collection, and evaluation costs go in `Demonstration and Pilot Activities`.

For Implementation:

- Action Plan updates, supplemental planning, and demonstration activities bundled with the Implementation request go in `(A)`.
- NEPA, design, permits, approvals, engineering, and project development go in `(B)`.
- Construction, implementation, behavioral campaigns, operational/technology deployment, and public safety infrastructure execution go in `(C)`.

### 4. Compute funding columns
For each line item:

- `Total SS4A Project Cost = SS4A Federal Request + SS4A Non-Federal Match`.
- `Federal share = SS4A Federal Request / Total SS4A Project Cost`.
- `Match share = SS4A Non-Federal Match / Total SS4A Project Cost`.
- `Other Federal Funds` is reported separately and is not added to Total SS4A Project Cost.

Default allocation when user provides only total project cost:

- Federal request = up to 80% of total eligible SS4A project cost.
- Non-Federal match = at least 20% of total eligible SS4A project cost.
- Round to whole dollars and adjust the final line item so all totals reconcile exactly.

### 5. Preserve Excel template fidelity
When generating the completed workbook:

- Preserve the DOT template worksheet, headers, section labels, borders, fills, formulas, and subtotal/total rows.
- Do not rename required columns.
- Do not remove section rows, subtotal rows, or total rows.
- If a section is not applicable, leave it as $0 and keep the section visible.
- Insert additional rows only when necessary; copy formatting/formulas from adjacent component rows and update subtotals.
- Keep amounts as numeric values, not text strings.
- Use whole dollars and currency/accounting formatting.
- Ensure parent rows equal the sum of component rows.
- Ensure section subtotals equal the sum of parent rows.
- Ensure final total equals the sum of all section subtotals.
- Confirm no `#REF!`, `#VALUE!`, `#NAME?`, or other formula errors exist.

### 6. Align with SF-424 and Valid Eval key information
Compare workbook totals against application forms and portal questions:

- Total SS4A Federal Funds Requested
- Total SS4A Non-Federal Share
- Total SS4A Project Cost
- Total Other Federal Funds Used
- For Implementation: split Federal requests for `(A)`, `(B)`, and `(C)` must match the Implementation supplemental budget.

### 7. Review eligibility
Flag any line item that appears to be:

- Primarily unrelated to roadway safety.
- Exclusively focused on non-roadway modes.
- New roadway capacity for motor vehicles.
- Capacity expansion to improve motorist Level of Service without a clear safety nexus.
- Maintenance or state-of-good-repair work not tied to a safety project in the Action Plan.
- PTASP development/implementation as the primary activity.
- Previously incurred or pre-award cost.
- Not supported by the Action Plan when required.
- Unsupported by the narrative, cost estimate, or assumptions log.

Do not delete questionable costs silently; flag them in the review report with a recommendation.

## Worked examples
Use the example workbooks only as formatting and structure references, not as authoritative unit-cost sources:

- `examples/Gilbert_completed_planning_demo_budget.xlsx`
- `examples/PawneeCounty_completed_planning_demo_budget.xlsx`

They show how completed Planning/Demo budget sheets can preserve the official template while filling activity/component lines, subtotals, and the four required funding columns.

## Review severity definitions

- `FAIL`: must be corrected before submission; creates eligibility, arithmetic, or submission-consistency risk.
- `WARN`: may be acceptable but needs confirmation, documentation, or stronger narrative support.
- `PASS`: no issue found based on available inputs.
- `N/A`: not applicable to this grant type or activity.

## Standard review checks
Use `checklists/budget_review_checklist.md` and `checklists/excel_generation_checklist.md` as the minimum review. Add project-specific checks as needed.

## Common fixes

- If Federal share exceeds 80%, increase match or reduce SS4A Federal request.
- If a row has a Federal or match amount but no total, set total equal to Federal + match.
- If a line is vague, rename it to include activity, location/project, and deliverable.
- If the narrative contains a scope item missing from the budget, add it or explain why it has no SS4A cost.
- If the budget contains a line missing from the narrative, add narrative support or remove/reclassify the cost.
- If Other Federal Funds are used, identify the source and verify they are not counted as non-Federal match unless an explicit exception applies.
- If a filled workbook cannot be completed without unsupported assumptions, return a draft workbook plus a clear missing-input log.
