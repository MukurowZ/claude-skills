---
name: sky-saas
description: Build an editable PowerPoint deck in the Sky SaaS style - soft, clean product blue with pills. For B2B SaaS demos, product overviews and investor decks.
disable-model-invocation: true
argument-hint: "[topic, outline or source file]"
---

# Sky SaaS

Soft, clean product blue with pills. For B2B SaaS demos, product overviews and investor decks.

Read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it with style `sky-saas`. Request: $ARGUMENTS

- Pills for feature labels and status; cards for one feature each.
- Screenshots deserve the biggest area on the slide.

```json
{
  "primary": "2563EB",
  "secondary": "4F46E5",
  "accent": "06B6D4",
  "bg": "F8FAFC",
  "surface": "FFFFFF",
  "text": "0F172A",
  "muted": "5B6B82",
  "cover_bg": "primary",
  "head": "Arial",
  "body": "Arial",
  "title_size": 28,
  "cover_size": 48,
  "rule": null,
  "card": {"radius": 16, "shadow": true},
  "decor": null
}
```
