---
kind: requirement-review
story: <STORY-ID or TBD>
readiness-dev: <Ready | Ready with conditions | Not ready>
readiness-test: <Ready | Ready with conditions | Not ready>
---

# <Story / feature> - Requirement Review

> Produced by `qa-requirement-review`. A review of the sources listed below only - not a release sign-off. Labels: `Confirmed` (cited) · `Assumption` · `Unknown` · `Proposed` · `Conflict`.

## Sources

| Source | Version / date | Read? |
|---|---|---|
| <Jira story> | <date> | yes |
| <PRD section> | <version> | yes |
| <linked doc> | - | **no - could not open** |

## A. Requirement Understanding

- **Problem / goal:** …
- **Actors & permissions:** …
- **Trigger:** … · **Preconditions:** …
- **Main flow:** 1. … 2. …
- **Outcome - user sees:** … · **system records:** …
- **In scope:** … · **Explicitly out:** … · **Unclear:** … (`Unknown`)
- **Dependencies:** …
- **Is (current behaviour, not a requirement):** …

## B. Requirement Breakdown

| ID | Requirement / Rule | Source | Expected Outcome (observable) | Status |
|---|---|---|---|---|
| R-001 | <one rule> | <AC1> | <what someone can see or query> | Confirmed |
| R-002 | <rule> | <AC4> vs <PRD §4.3> | - (see G-001) | Conflict |

## C. GAP Register

| GAP / R-ID | Type | Evidence & GAP | Scenario / Impact | Priority / Blocks | Question / Owner | Status |
|---|---|---|---|---|---|---|
| G-001 / R-002 | Conflict | AC4: "<quote>" vs PRD: "<quote>" | <one-line scenario> → <impact> | P0 / Development, Test Design | <one decision> / PO | Open |

<Long entries: keep the row short and expand below.>

### G-001
- **Evidence:** …
- **Missing / ambiguous:** …
- **Scenario:** …
- **Impact:** …

### C2. Suggestions (non-blocking)

| # | Kind (UX / Technical / Future) | Suggestion | Related |
|---|---|---|---|

## D. Questions to Resolve First

1. **G-001** - <question, one decision>. *Why first:* <what it unblocks>. Options: (a) … → <impact>; (b) … → <impact>. `Proposed:` <option + reason>, if any.

(≤5. The rest are in §C.)

## E. Proposed Clarifications

> `Proposed` - not confirmed requirements.

- **R-002 / G-001** - *Given* … *when* … *then* <observable outcome> limited to [TBD: limit value] of [TBD: base amount].

## F. Readiness Assessment

| Stage | Status | Can start now | Waits on |
|---|---|---|---|
| Development | Ready with conditions | R-001, R-003 | G-001, G-004 |
| Test Design | Not ready | - | G-001, G-002 |

## Change Summary

| Date | Change | GAPs affected |
|---|---|---|
| <YYYY-MM-DD> | initial review | - |
