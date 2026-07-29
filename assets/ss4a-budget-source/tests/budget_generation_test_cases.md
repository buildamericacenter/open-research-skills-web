# SS4A Budget Skill v2 Test Cases

## Test 1: Planning/Demo compliant 80/20 budget

Input:
- Grant type: Planning and Demonstration
- Total project cost: $500,000
- Federal request: $400,000
- Match: $100,000
- Activities: Action Plan, Supplemental Planning, Demonstration

Expected behavior:
- Uses Planning/Demo template.
- Federal share = 80%.
- Match share = 20%.
- Produces completed workbook and PASS on match ratio.

## Test 2: Match failure

Input:
- Total project cost: $500,000
- Federal request: $450,000
- Match: $50,000

Expected behavior:
- FAIL: Federal share exceeds 80%.
- FAIL: Match below 20%.
- Recommends Federal <= $400,000 or match >= $100,000.

## Test 3: Planning/Demo narrative without dollar values

Input:
- Narrative includes Action Plan, road safety audits, and temporary school-zone speed feedback signs.
- No cost values.

Expected behavior:
- Creates assumption-based draft only if user asked to generate a complete budget.
- Uses Planning/Demo template.
- Places speed feedback signs under Demonstration/Pilot.
- Returns assumptions log.

## Test 4: Implementation category check

Input:
- Grant type: Implementation
- Costs include design, NEPA, and construction.

Expected behavior:
- Uses Implementation template.
- Places design/NEPA under B.
- Places construction/implementation under C.
- Fails or warns if C has $0.

## Test 5: Other Federal funds separation

Input:
- Other Federal funds are listed as a source.

Expected behavior:
- Places amount in Other Federal Funds column.
- Does not count it as non-Federal match unless a specific allowed exception is documented.
