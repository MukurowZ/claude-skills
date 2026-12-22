---
name: consulting-grid
description: Build an editable PowerPoint deck in the Consulting Grid style - sharp, data-dense navy on white with red callouts. For strategy decks, steering-committee reports and business reviews.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Consulting Grid

Sharp, data-dense navy on white with red callouts. For strategy decks, steering-committee reports and business reviews.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `consulting-grid`. Request: $ARGUMENTS

- Every title is a full-sentence conclusion; the body proves it. Two title lines are fine.
- Red is for the key number only. Cite the source at the bottom left in 12pt muted text.
- Dense is fine, crowded is not: align everything to one grid.

```json
{
  "primary": "0B2545",
  "secondary": "5B6B82",
  "accent": "C0392B",
  "bg": "FFFFFF",
  "surface": "F4F6F8",
  "text": "0B2545",
  "muted": "556479",
  "cover_bg": "primary",
  "head": "Arial",
  "body": "Arial",
  "title_size": 24,
  "cover_size": 44,
  "rule": {"color": "primary", "w": 0, "h": 0.012},
  "card": {"radius": 0, "border": "muted"},
  "decor": null
}
```
