---
name: bold-tech
description: Build an editable PowerPoint deck in the Bold Tech style - near-black with cyan top lines. For engineering reviews, developer-facing decks and platform updates.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Bold Tech

Near-black with cyan top lines. For engineering reviews, developer-facing decks and platform updates.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `bold-tech`. Request: $ARGUMENTS

- Dark on every slide, not only the cover. Sharp corners throughout.
- Put code, ids and metrics in `Consolas` or `Courier New` when they need to line up.

```json
{
  "primary": "22D3EE",
  "secondary": "0EA5E9",
  "accent": "A3E635",
  "bg": "0B1120",
  "surface": "111827",
  "text": "F9FAFB",
  "muted": "9CA3AF",
  "cover_bg": "bg",
  "head": "Arial",
  "body": "Arial",
  "title_size": 30,
  "cover_size": 54,
  "rule": {"color": "primary", "w": 0, "h": 0.02},
  "card": {"radius": 0, "top": "primary"},
  "decor": null
}
```
