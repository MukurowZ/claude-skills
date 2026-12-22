# claude-skills

Personal, cross-project [Claude Code](https://claude.com/claude-code) skills. Lives in
its own repo so it syncs across every device.

## Skills

- **adopt-skill** — vet a third-party skill before installing it (malicious code, prompt injection, data theft, fraud, licence), keep only its best parts as your own skill, then symlink and push. Ships a read-only scanner.
- **amigos** — four-perspective (BA/Dev/QA/Ops) adversarial spec review that hardens a draft into a 9-section design doc; Open Questions carry priority · blocks · owner, source conflicts are parked not picked.
- **codebase-memory** — quick reference for the codebase-memory-mcp knowledge-graph tools (search_graph, trace_path, Cypher via query_graph); structural code queries in ~500 tokens instead of grep sweeps.
- **create-branch** — branch named `<type>/<slug>` (conventional-commit types); pushes to its own same-name remote branch, never the base.
- **create-pull-request** — PR whose base is the branch's real ancestor (reflog / merge-base detected); draft or ready (default ready).
- **design-views** — four short views (Tree level · Tree stack · System design · Object) in every spec/plan/ticket, sized by concrete big/small triggers (outline first for big work, then detail per slice); setup step installs a global CLAUDE.md rule that hooks plugin skills without editing them.
- **html-to-pug-vue** — convert HTML → Pug with Vue directive support.
- **knowledge-vault** — bootstrap + resolve a centralized, namespaced planning-artifact vault shared across repos (`vault.js init|locate|resolve`); namespace isolation keeps unrelated clients apart.
- **opus-worker-fable-advisor** — advisor skill.
- **power-point** — editable PowerPoint decks in 12 styles, installed as a plugin folder: `/power-point:deck` picks a style with you, `/power-point:<style>` (e.g. `/power-point:dark-elegant`) goes straight to one. Needs `python-pptx`; style presets adapted from an MIT-licensed project, see `power-point/CREDITS.md`.
- **principal-solution-architect** — read-only, evidence-based production-readiness review of a whole system: C4 diagrams, FMEA, P0–P3 risk register, fix interaction audit, go/no-go verdict and roadmap; 15 Markdown docs in Thai, written to the vault.
- **qa-requirement-review** — QA/BA requirement review before implementation: evidence-labelled (Confirmed / Assumption / Unknown / Proposed / Conflict) R-id breakdown, P0–P3 GAP register with blocks + owner, ≤5 first-round questions, Dev vs Test-Design readiness. With the qa-review rule (via `/setup-claude-skills`) it runs automatically after brainstorming / amigos / wayfinder / to-prd / shaping finish a spec, before any plan or code.
- **qa-test-design** — draft BDD test cases from a story/AC for human review: one behaviour per case, no invented expected results (blocked coverage instead), coverage matrix with an explicit denominator, always Draft / Not Run.
- **react-classname-extract** — add a filename-derived semantic root `className` to every React component.
- **setup-claude-skills** — `/setup-claude-skills`: one-time per-device setup (vault location, design-views + qa-review rules in `~/.claude/CLAUDE.md`); explores, shows a draft, writes only on yes.
- **thai-document** — runs by itself whenever a report, deck or document contains Thai: natural wording through `thai-humanizer` without touching facts or register, plus Thai font, spacing and line-break checks. The casual-voice rule draws on ideas, not text, from `ivangdavila/thai` (no licence found; read in the [openclaw mirror](https://github.com/dvcrn/openclaw-skills-marketplace) at `931184f`).
- **thai-humanizer** — removes AI-sounding phrasing from Thai text. Unmodified copy of [citelogics-th/thai-humanizer](https://github.com/citelogics-th/thai-humanizer) at `17615e9` (MIT, licence included).
- **wayfinder-next** — spawn one background task chip per wayfinder ticket (`#RR-LNN-<short title>`), with run-counter allocation, blocker/claim validation, and self-contained kickoff prompts.

## Third-party skills (not vendored here — installed per-device, always latest)

Matt Pocock's set is managed by its own installer, so it stays current on its own.
Don't copy it into this repo (it would fork + go stale). On each device:

```bash
npx skills@latest add mattpocock/skills   # install
npx skills@latest update -g -y            # update global skills to latest
```

## Install on a new device

One command, no clone needed (published as [`@mukurowz/claude-skills`](https://www.npmjs.com/package/@mukurowz/claude-skills)):

```bash
npx @mukurowz/claude-skills@latest   # copies every skill into ~/.claude/skills/
```

Then, once per device, run **`/setup-claude-skills`** in Claude Code — the installer never edits
`~/.claude/CLAUDE.md` itself, and prints a reminder while setup is pending.

Re-run the same command to upgrade. Skills installed this way are **copies** (the npx
cache is ephemeral, so symlinks would dangle); a marker file inside each copied dir lets
re-runs refresh them safely without touching skills managed by anything else.

Or, for a device that hacks on the skills themselves — clone and symlink:

```bash
git clone <this-repo-url> ~/claude-skills
~/claude-skills/install.sh            # or: node ~/claude-skills/bin/install.js
```

`install.sh` / `bin/install.js` symlink each skill dir into `~/.claude/skills/`
(idempotent, collision-safe, re-run after adding skills). A checkout's symlinks always
win — the npx installer skips any skill already managed elsewhere.

## Add a skill

Drop a new `<skill-name>/SKILL.md` in this repo, commit, `./install.sh`. Other devices: `git pull && ./install.sh`.
