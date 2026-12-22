---
name: deck
description: Use when the user asks for a PowerPoint deck, presentation or .pptx slides to be created or restyled, names one of the styles here (corporate blue, minimal mono, vibrant gradient, dark elegant, soft pastel, bold tech, consulting grid, coral studio, emerald finance, monochrome keynote, sky SaaS, terracotta editorial), or wants a deck built on their own .pptx template or brand colours. Not for HTML slides, or for small edits to an existing deck.
argument-hint: "[style or template.pptx] [topic, outline or source file]"
---

# Deck

Pick the look, then read `${CLAUDE_PLUGIN_ROOT}/WORKFLOW.md` and follow it. Request: $ARGUMENTS

**Style named?** Use it. **Not named?** Choose from the table by audience, say which one and why in a line, and go on.
Read `${CLAUDE_PLUGIN_ROOT}/skills/<style>/SKILL.md` for its rules and values.

| Audience or purpose | Style |
|---|---|
| Annual report, institution | `corporate-blue` |
| Technical, legal, editorial | `minimal-mono` |
| Launch, marketing, startup pitch | `vibrant-gradient` |
| Board, luxury, awards | `dark-elegant` |
| Education, wellness, team | `soft-pastel` |
| Engineering, developers | `bold-tech` |
| Strategy, steering committee, dense data | `consulting-grid` |
| Agency, social, consumer brand | `coral-studio` |
| Banking, audit, investors | `emerald-finance` |
| Keynote, one message per slide | `monochrome-keynote` |
| SaaS product, demo | `sky-saas` |
| Hospitality, lifestyle, non-profit | `terracotta-editorial` |

**Brand colours given?** Start from the nearest style and override values: `Deck("sky-saas", primary="0F766E")`.

**The user's own .pptx template?** The template wins; do not use `kit.py`. If a `pptx` skill is available
(such as `anthropic-skills:pptx`), use it. Otherwise open the template with python-pptx, list its layouts and
placeholders, and fill those rather than drawing over them. Work on a copy, then do steps 1, 4 and 5 of the workflow.
