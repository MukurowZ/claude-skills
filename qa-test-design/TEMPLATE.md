---
kind: test-cases
story: <STORY-ID or STORY-TBD>
review-status: Draft - Pending Human Review
---

# <Story> - Draft Test Cases

## A. Draft Summary

- **Story / scope covered:** …
- **Sources used:** <story (date)>, <AC>, <PRD vX>, <requirement-review.md>, <SOP> · **Could not open:** …
- **Convention:** Team-defined (<SOP name>) | Proposed (no SOP / template given)
- **Cases:** <n> drafted · <m> behaviours blocked
- **Limits / waiting on:** …
- **Overall:** Draft - Pending Human Review

## B. Draft Test Cases

### DRAFT-<STORY-ID>-TC-001 - <behaviour> when <key condition>

| Field | Value |
|---|---|
| Reference | <STORY-ID> / AC2 / R-003 |
| Source | <AC2: "quote"> |
| Test type | Positive / Negative / Boundary / State / Recovery / Integration / Concurrency / Regression |
| Proposed priority | <team scale> - <one-line reason> |
| Test data | <key values; mark which come from the requirement vs chosen sample> |
| Review status | Draft |
| Execution status | Not Run |

```gherkin
Scenario: <behaviour> when <key condition>
  Given <actor, permission, state, data that matter>
  And <extra condition, if any>
  When <one action or event>
  Then <observable outcome from the source>
  And <direct consequence of the same behaviour, if any>
```

- **Cleanup:** <only if data persists>
- **Review notes:** <only when something needs a reviewer's eye>

## C. Coverage Matrix

| AC / Requirement | Behaviour | Draft cases | Coverage status | Missing / blocked item |
|---|---|---|---|---|
| AC1 | <behaviour> | TC-001, TC-002 | Drafted | - |
| AC4 | <behaviour> | - | Blocked | Q1 / G-001 |

Denominator: <n> behaviours across <k> ACs. Drafted <a> · Partially <b> · Blocked <c> · N/A <d>.

## D. Questions / Blocked Coverage

| # | Requirement | Missing decision or data | Effect on test design | Question |
|---|---|---|---|---|
| Q1 | AC4 / G-001 | <what is missing> | <which cases cannot be written> | <one decision> |

## E. Human Review Checklist

- [ ] Expected behaviour in <cases> matches Product intent - especially <the inference flagged in TC-…>
- [ ] Domain language and test data are right
- [ ] No important case missing, no duplicates
- [ ] Priorities fit the risk
- [ ] Naming / format fits the target tool

## Change Summary

| Date | Change | Cases (old → new) | Why |
|---|---|---|---|
