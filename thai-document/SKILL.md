---
name: thai-document
description: MUST load together with, and before, any file-building skill (pptx, power-point, docx, pdf, xlsx, docs) whenever the output has Thai text or the request is written in Thai - สไลด์, PowerPoint, รายงาน, เอกสาร, ข้อเสนอ, report, deck, proposal. Those skills do not cover Thai; this one adds natural Thai wording and correct Thai fonts, spacing and line breaks. Not for chat replies, code comments or English-only documents.
---

# Thai document

Runs alongside the skill that builds the file (`power-point:deck`, docx, pdf…). That skill owns structure and
layout; this one owns the Thai text.

## 1. Wording, before building

Load the `thai-humanizer` skill and apply its patterns to the Thai text silently: put only the final text in the
file, not its drafts or its "what still looks like AI" notes. For documents, these limits override it:

- **Never add or change facts.** No new dates, figures, claims, opinions or anecdotes to make text feel human.
- **Keep the register.** Reports, proposals and board decks stay formal or semi-formal: no slang, no ครับ/ค่ะ/นะ.
- **Casual only when the piece is casual** (a team party deck, a caption, an invitation to friends) or the user asks.
  Then written-style Thai is the mistake: use spoken words, and pick one pronoun and one set of polite endings that fit
  the speaker and the reader, and keep them throughout. Particles (นะ, สิ, เลย) go where someone would say them, not on
  every line. Laughter (555), stretched vowels and strong slang (โคตร) only between friends; never กู/มึง unasked. If
  the speaker's gender is unknown, write around ครับ/ค่ะ instead of guessing.
- **Keep precise terms.** `อย่างมีนัยสำคัญ` stays when it reports a statistical test; legal wording, product names,
  quotations and stated uncertainty stay as they are.
- **Keep useful structure.** Tables, lists and summary sections stay; cut only empty ones.
- One term per concept throughout, in Thai or English, whichever the audience uses.

## 2. Typography, while building

- Use a font with Thai glyphs that exists on the reader's machine, and set it as the complex-script font too
  (`a:cs` in PowerPoint, `w:cs` in Word); setting only the Latin font leaves Thai on a fallback.
- No letter-spacing and no fake italics on Thai. Give lines room for stacked vowels and tone marks: about 1.4 or
  more in documents, looser than the Latin default on slides.
- Left-align rather than justify. Thai has no spaces between words, so check that lines do not break inside a word.
- Use one digit system (Arabic or Thai) and one calendar (พ.ศ. or ค.ศ.) per document; follow the user's source.

## 3. Check

Render it and look at the pages: clipped tone marks, empty boxes, mid-word breaks, mixed fonts. If nothing could
render, tell the user the Thai text was not visually checked.
