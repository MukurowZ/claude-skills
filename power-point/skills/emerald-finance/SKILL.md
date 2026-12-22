---
name: emerald-finance
description: Build an editable PowerPoint deck in the Emerald Finance style - understated green with thin gold rules and bordered cards. For banking, insurance, audit, governance and investor reports.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Emerald Finance

Understated green with thin gold rules and bordered cards. For banking, insurance, audit, governance and investor reports.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `emerald-finance`. Request: $ARGUMENTS

- Restraint: gold appears in the title rule and small marks only.
- Prefer tables and one clear chart over decoration.

```json
{
  "primary": "064E3B",
  "secondary": "059669",
  "accent": "C9A227",
  "bg": "FFFFFF",
  "surface": "F0FDF4",
  "text": "064E3B",
  "muted": "4B5F58",
  "cover_bg": "primary",
  "head": "Georgia",
  "body": "Arial",
  "title_size": 28,
  "cover_size": 48,
  "rule": {"color": "accent", "w": 0.6, "h": 0.025},
  "card": {"radius": 10, "border": "secondary"},
  "decor": null
}
```
