---
name: monochrome-keynote
description: Build an editable PowerPoint deck in the Monochrome Keynote style - black stage, huge white type, one blue mark. For product launches, keynote openers and single-message slides.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Monochrome Keynote

Black stage, huge white type, one blue mark. For product launches, keynote openers and single-message slides.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `monochrome-keynote`. Request: $ARGUMENTS

- One idea per slide: a line, a number or a picture. Move the rest to speaker notes.
- Body text 20pt or larger. Blue on one word or mark at most.
- If the content needs tables and bullets, say so and suggest another style.

```json
{
  "primary": "FFFFFF",
  "secondary": "8E8E93",
  "accent": "2997FF",
  "bg": "000000",
  "surface": "161616",
  "text": "FFFFFF",
  "muted": "9A9AA0",
  "cover_bg": "bg",
  "head": "Arial",
  "body": "Arial",
  "title_size": 36,
  "cover_size": 80,
  "rule": null,
  "card": {"radius": 0},
  "decor": null
}
```
