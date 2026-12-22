# Deck workflow

Output is a native .pptx: real titles, text, tables and charts the user can edit in PowerPoint.

Needs `python-pptx`; rendering also needs `pymupdf` and either LibreOffice or PowerPoint on macOS. If one is
missing, name it and ask before installing.

**Any Thai text in the deck?** Load the `thai-document` skill first, if installed, and follow it through every step.

## 1. Outline

Settle audience, goal and length from the request; ask only if a wrong guess would waste the deck. Write one line
per slide: the title as a claim ("Churn fell by a third", not "Churn"), plus the evidence that proves it.
Never invent figures: use the user's, or mark them as placeholders in the slide and tell the user.
For more than 8 slides, show the outline before building.

## 2. Pick a shape per slide

Choose by content, and vary it: comparison → two cards; steps → a row of numbered cards; trend → line chart;
ranking → bar chart; exact values → table; one number → huge number plus one sentence. Avoid a run of bullet slides.

## 3. Build

Write the build script next to the deck, so later edits are a re-run. Style colours are theme colours, so the
user can recolour the deck from PowerPoint's Design tab.

```python
import sys; sys.path.insert(0, "<plugin root>/scripts")
from kit import Deck, W, MARGIN      # inches; slide is 13.333 x 7.5; content area is y 1.75 to 6.85

d = Deck("sky-saas")
d.cover("Quarterly review", "Product team", notes="Welcome everyone.")
s = d.slide("Activation rose after the new onboarding")
d.chart(s, "column", ["Q1", "Q2", "Q3"], {"Activated": [31, 38, 47]}, MARGIN, 1.8, 7.2, 4.8)
d.card(s, 8.3, 1.8, 4.3, 2.2, "What changed", ["- Three steps, not seven", "- Import from a file"])
d.save("review.pptx")                # prints CHECK lines
```

| Call | Notes |
|---|---|
| `cover(title, subtitle, notes)` | also for sections and the closing slide |
| `slide(title, notes)` | title, rule, slide number |
| `card(s, x, y, w, h, title, body, fill="surface", size=14)` | text sits inside the shape |
| `text(s, text, x, y, w, h, size=16, color="text", bold, align, anchor, head)` | a list makes paragraphs; `"- "` makes bullets |
| `pill(s, text, x, y, w)` · `rect(s, x, y, w, h, fill, radius)` | labels, blocks |
| `table(s, rows, x, y, w, row_h, col_w)` | first row is the header |
| `chart(s, kind, categories, {name: values}, x, y, w, h, number_format=...)` | `column` `bar` `line` `stacked` `doughnut` |
| `picture(s, path, x, y, w, alt)` | alt text is required |

Colour roles: `primary secondary accent bg surface text muted`. Use `d.ink(role)` for text placed on a filled role.

## 4. Render and look

```bash
python3 "<plugin root>/scripts/render.py" deck.pptx
```

Fix every `CHECK` line or know why it is wrong. Then open `sheet.png` for rhythm and **each** `slide-NN.png` for
detail. Look for: cut-off or crowded text, uneven gaps, misaligned edges, weak contrast, a title that wraps into the
content, an empty half slide, three slides in a row with the same layout, leftover placeholder text.

## 5. Fix, then hand over

Fix, render again and look again until a full pass finds nothing. Give the user the .pptx path, the style used, any
placeholder figures, and what was not checked. If nothing could render, say the deck was not visually checked.
