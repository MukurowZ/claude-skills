---
name: vibrant-gradient
description: Build an editable PowerPoint deck in the Vibrant Gradient style - violet to magenta background with glassy cards. For product launches, marketing and startup pitches.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Vibrant Gradient

Violet to magenta background with glassy cards. For product launches, marketing and startup pitches.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `vibrant-gradient`. Request: $ARGUMENTS

- The gradient is already loud: few elements, short text, one amber highlight.
- Use pills for labels. Keep small text inside cards, where contrast is highest.

```json
{
  "primary": "FFFFFF",
  "secondary": "F9A8D4",
  "accent": "FBBF24",
  "bg": "5B21B6",
  "surface": "3B0F73",
  "text": "FFFFFF",
  "muted": "EDE9FE",
  "cover_bg": "bg",
  "head": "Trebuchet MS",
  "body": "Trebuchet MS",
  "title_size": 30,
  "cover_size": 54,
  "rule": null,
  "card": {"radius": 24},
  "decor": null,
  "bg_to": "9D174D",
  "surface_alpha": 0.5
}
```
