<!-- qa-review:rule -->
## QA review between spec and implementation

When a spec or PRD is finished — by `superpowers:brainstorming`, `amigos`,
`mattpocock-skills:wayfinder` (destination reached), `to-prd` or `shaping` — run
**`qa-requirement-review`** on it before `superpowers:writing-plans`, `to-issues`,
`superpowers:executing-plans` or any code. This applies even though those skills don't mention
it; it slots in ahead of their "next step".

- **Order:** spec → `qa-requirement-review` → (`amigos`, if hardening) → `qa-test-design` once
  Test Design is at least *Ready with conditions* → plan / issues. Plans and TDD cite the
  R- and test-case ids.
- **Gate:** Development *Not ready* → show the ≤5 questions and wait; no plan built on a guess.
  *Ready with conditions* → the plan covers only the R-ids that can start.
- **Once per spec version.** Re-run only when the spec changed after the register's last Change
  Summary. A change with no behaviour change (pure refactor, typo) is exempt — say so in one line.
<!-- /qa-review:rule -->
