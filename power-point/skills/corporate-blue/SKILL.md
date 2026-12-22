---
name: corporate-blue
description: Build an editable PowerPoint deck in the Corporate Blue style - rounded, classic navy with a yellow accent. For annual reports, finance and institutional decks.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Corporate Blue

Rounded, classic navy with a yellow accent. For annual reports, finance and institutional decks.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `corporate-blue`. Request: $ARGUMENTS

- Navy carries headers, tables and the lead chart series; yellow marks one thing per slide, never text on white.
- White cards on the pale background; three or four per slide at most.

```json
{
  "primary": "1E3A8A",
  "secondary": "3B82F6",
  "accent": "FACC15",
  "bg": "F8FAFC",
  "surface": "FFFFFF",
  "text": "0F172A",
  "muted": "5B6B82",
  "cover_bg": "primary",
  "head": "Arial",
  "body": "Arial",
  "title_size": 28,
  "cover_size": 48,
  "rule": {"color": "accent", "w": 0.9, "h": 0.05},
  "card": {"radius": 12, "shadow": true},
  "decor": null
}
```
