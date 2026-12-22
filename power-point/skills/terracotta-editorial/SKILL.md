---
name: terracotta-editorial
description: Build an editable PowerPoint deck in the Terracotta Editorial style - warm paper tones, serif headlines, wide margins. For hospitality, lifestyle brands, non-profits and editorial reports.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Terracotta Editorial

Warm paper tones, serif headlines, wide margins. For hospitality, lifestyle brands, non-profits and editorial reports.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `terracotta-editorial`. Request: $ARGUMENTS

- Fewer, larger elements: one picture or quote can hold a slide.
- Keep at least an inch of side margin around text.

```json
{
  "primary": "7C4A3A",
  "secondary": "5B6D4F",
  "accent": "E8B04B",
  "bg": "F7F1E8",
  "surface": "FFFFFF",
  "text": "3A2E28",
  "muted": "6F6055",
  "cover_bg": "primary",
  "head": "Georgia",
  "body": "Arial",
  "title_size": 30,
  "cover_size": 50,
  "rule": {"color": "accent", "w": 0.7, "h": 0.03},
  "card": {"radius": 14},
  "decor": null
}
```
