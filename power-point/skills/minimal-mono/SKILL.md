---
name: minimal-mono
description: Build an editable PowerPoint deck in the Minimal Mono style - sharp black and white with one red accent. For editorial, technical, legal and consulting documents.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Minimal Mono

Sharp black and white with one red accent. For editorial, technical, legal and consulting documents.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `minimal-mono`. Request: $ARGUMENTS

- Red on one word, number or line per slide.
- Separate content with hairlines and white space; no shadows, no rounded corners.

```json
{
  "primary": "111111",
  "secondary": "6B7280",
  "accent": "DC2626",
  "bg": "FFFFFF",
  "surface": "F5F5F5",
  "text": "111111",
  "muted": "5F6673",
  "cover_bg": "bg",
  "head": "Arial",
  "body": "Arial",
  "title_size": 28,
  "cover_size": 48,
  "rule": {"color": "text", "w": 0, "h": 0.012},
  "card": {"radius": 0},
  "decor": null
}
```
