# GAP dimensions

Scan only the dimensions the feature touches, and say why each one applies. A dimension that does not apply is skipped, not padded with generic questions.

## Business & Scope
- Is the goal stated, and is scope bounded?
- Which rule wins when two rules apply at once?
- Exceptions, eligibility, per-tenant / per-branch / per-user limits?

## Flow & State
- Start, end, every state transition - all named?
- Cancel, go back, repeat, resume from where it stopped?
- What is allowed and forbidden in each state?
- On failure: what is the outcome, and how is it recovered?

## Data & Validation
- Required vs optional vs default vs `null` vs empty - distinct?
- Ranges, formats, uniqueness?
- Which system is the source of truth?
- Does an edit apply retroactively?
- Units, time, timezone, rounding, order of calculation?

## Concurrency & Integration
- Two users / two devices / two tabs at once - which result?
- Duplicate request, duplicate event, out-of-order event?
- Does a timeout mean *failed* or *outcome unknown*?
- One system succeeds, another fails - how is that detected and recovered?
- Retry, reconciliation, manual recovery - is the behaviour specified?

## UX & Communication
- Loading, empty, error, success, stale-data states?
- Does the user know whether it succeeded, failed, or is still pending?
- Refresh, back, app closed, network lost - effect?

## Security & Non-functional
- Who may see / change which data?
- Isolation between users, tenants, branches?
- Performance, availability, audit, privacy - measurable?
- Compatibility, migration, effect on existing data?

## Testability
- Can an expected result be stated for each rule?
- Do "fast", "correct", "appropriate", "easy" have a measure?
- Where is the outcome observed - UI, API, DB, event, log?
- Can the data and environment be prepared?
