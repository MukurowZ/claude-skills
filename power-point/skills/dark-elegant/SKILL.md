---
name: dark-elegant
description: Build an editable PowerPoint deck in the Dark Elegant style - midnight navy with gold and corner dots. For board decks, luxury brands, awards and keynotes.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Dark Elegant

Midnight navy with gold and corner dots. For board decks, luxury brands, awards and keynotes.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `dark-elegant`. Request: $ARGUMENTS

- Gold is for the number or line that matters; body text stays off-white.
- Generous margins. Prefer two large cards to four small ones.

```json
{
  "primary": "D4AF37",
  "secondary": "8FA3C2",
  "accent": "E8D9A0",
  "bg": "0F172A",
  "surface": "1E293B",
  "text": "F1F5F9",
  "muted": "A3B1C6",
  "cover_bg": "bg",
  "head": "Georgia",
  "body": "Arial",
  "title_size": 28,
  "cover_size": 48,
  "rule": {"color": "primary", "w": 0.9, "h": 0.03},
  "card": {"radius": 8, "dots": true},
  "decor": null
}
```
