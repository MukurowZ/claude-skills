---
name: coral-studio
description: Build an editable PowerPoint deck in the Coral Studio style - playful coral and teal with soft blobs. For creative agencies, social and consumer brand pitches.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Coral Studio

Playful coral and teal with soft blobs. For creative agencies, social and consumer brand pitches.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `coral-studio`. Request: $ARGUMENTS

- The blobs bleed off the corners by design; keep text clear of the top right on covers.
- Coral for shapes and big numbers, teal for reading text.

```json
{
  "primary": "0F3D3E",
  "secondary": "E85D3A",
  "accent": "FFD166",
  "bg": "FFF6F0",
  "surface": "FFFFFF",
  "text": "0F3D3E",
  "muted": "56696A",
  "cover_bg": "primary",
  "head": "Trebuchet MS",
  "body": "Trebuchet MS",
  "title_size": 30,
  "cover_size": 54,
  "rule": null,
  "card": {"radius": 20, "shadow": true},
  "decor": "blobs"
}
```
