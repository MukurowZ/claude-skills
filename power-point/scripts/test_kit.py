"""Self-check: python3 test_kit.py [out_dir]. Builds one sample deck per style and checks contrast and layout."""
import sys
import tempfile
from pathlib import Path

from kit import MARGIN, NUMERIC, W, Deck, contrast, load_style, styles

out = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp())
out.mkdir(parents=True, exist_ok=True)
assert len(styles()) == 12, styles()

assert all(map(NUMERIC.match, ("5", "-5", "$5", "-$5", "$-5", "($5)", "¥5", "₹5", "฿5", "€5", "£5", "~5%", "−₩5")))
assert not any(map(NUMERIC.match, ("Q1", "- 5 items", "#1", "$", "")))


def sample(name):
    label = name.replace("-", " ").title()
    d = Deck(name)
    d.cover(label, "Sample deck with placeholder figures", notes="Say hello.")
    s = d.slide("Three steps take a new customer live in a week")
    w = (W - 2 * MARGIN - 0.6) / 3
    for i, (t, b) in enumerate((("Connect", "Link the data source and check access with the owner."),
                                ("Configure", ["- Pick a template", "- Set the approval rule"]),
                                ("ส่งมอบงาน", "ทีมงานตรวจสอบข้อมูลและเปิดใช้งานระบบพร้อมกัน"))):
        d.pill(s, f"Step {i + 1}", MARGIN + i * (w + 0.3), 1.85, 0.95)
        d.card(s, MARGIN + i * (w + 0.3), 2.35, w, 2.3, t, b, size=16)
    d.card(s, MARGIN, 5.0, W - 2 * MARGIN, 1.2, "", "Most delays come from step one, so start access requests early.",
           fill="primary", size=18, anchor="middle")
    s = d.slide("Sign-ups doubled, support load stayed flat")
    d.chart(s, "column", ["Q1", "Q2", "Q3", "Q4"], {"Sign-ups": [120, 160, 205, 248], "Tickets": [80, 84, 79, 82]},
            MARGIN, 1.8, 7.0, 4.9)
    d.text(s, "2x", 8.3, 1.9, 4.3, 1.3, size=72, color="primary", bold=True, head=True)
    d.text(s, "Sign-ups per quarter, first to last", 8.3, 3.3, 4.3, 0.4, size=16, color="muted")
    d.table(s, [["Quarter", "Sign-ups", "Tickets"], ["Q1", "120", "80"], ["Q4", "248", "82"]], 8.3, 4.2, 4.3)
    d.prs.save(out / f"{name}.pptx")
    return d


for name in styles():
    st = load_style(name)
    for bg in filter(None, (st["bg"], st.get("bg_to"))):
        for role, need in (("text", 7), ("muted", 4.5), ("primary", 3), ("secondary", 3)):
            assert contrast(st[role], bg) >= need, f"{name}: {role} on {bg} is {contrast(st[role], bg):.2f}"
    assert contrast(st["text"], st["surface"]) >= 7 and contrast(st["muted"], st["surface"]) >= 4.5, name
    d = sample(name)
    for role in (st["cover_bg"], "primary"):
        assert contrast(st[d.ink(role)], st[role]) >= 4.5, f"{name}: ink on {role}"
    for role in ("secondary", "accent", "muted"):  # chart labels drawn on a fill
        assert contrast(st[d.ink(role)], st[role]) >= 3, f"{name}: ink on {role}"
    assert not d.check(), (name, d.check())

s = d.slide("Every other chart kind builds")
for i, kind in enumerate(("bar", "line", "stacked", "doughnut")):
    d.chart(s, kind, ["A", "B"], {"One": [3, 5], "Two": [2, 4]}, MARGIN + i * 3, 1.8, 2.8, 4)

bad = Deck("sky-saas")
s = bad.slide("Bad slide")
bad.text(s, "word " * 200, 1, 2, 3, 1)
bad.text(s, "over", 2, 2.5, 3, 1)
bad.rect(s, 12, 6, 3, 1)
found = "\n".join(bad.check())
assert all(k in found for k in ("needs", "overlaps", "off the slide")), found
print("ok", out)
