"""Render a .pptx to one PNG per slide plus sheet.png:  python3 render.py deck.pptx [out_dir]

Uses LibreOffice when installed, otherwise Microsoft PowerPoint on macOS. Needs PyMuPDF (pip: pymupdf).
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz

SCRIPT = """on run argv
  with timeout of 90 seconds
    tell application "Microsoft PowerPoint"
      open POSIX file (item 1 of argv)
      set p to presentation (item 3 of argv)
      save p in POSIX file (item 2 of argv) as save as PDF
      close p saving no
    end tell
  end timeout
end run"""
# PowerPoint is sandboxed: outside its own container it stops at a "Grant File Access" prompt for every deck.
SANDBOX = Path.home() / "Library/Containers/com.microsoft.Powerpoint/Data/tmp"


def to_pdf(src, out):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    pdf = out / (src.stem + ".pdf")
    pdf.unlink(missing_ok=True)
    if soffice:
        with tempfile.TemporaryDirectory() as profile:
            subprocess.run([soffice, f"-env:UserInstallation={Path(profile).as_uri()}", "--headless", "--convert-to", "pdf",
                            "--outdir", str(out), str(src)], check=True, timeout=180, capture_output=True)
    elif sys.platform == "darwin" and Path("/Applications/Microsoft PowerPoint.app").exists():
        SANDBOX.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="render-", dir=SANDBOX) as tmp:
            copy = Path(tmp) / f"{Path(tmp).name}.pptx"  # unique name: never touches a deck the user has open
            shutil.copy(src, copy)
            subprocess.run(["osascript", "-e", SCRIPT, str(copy), str(copy.with_suffix(".pdf")), copy.name],
                           check=True, timeout=100)
            shutil.copy(copy.with_suffix(".pdf"), pdf)
    else:
        sys.exit("No renderer: install LibreOffice, or export the deck to PDF by hand and pass the PDF instead.")
    if not pdf.exists():
        sys.exit(f"Renderer produced no PDF at {pdf}")
    return pdf


def main():
    src = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.parent / (src.stem + "-render")
    out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(src if src.suffix.lower() == ".pdf" else to_pdf(src, out))
    for i, page in enumerate(doc, 1):
        page.get_pixmap(matrix=fitz.Matrix(1280 / page.rect.width, 1280 / page.rect.width)).save(out / f"slide-{i:02}.png")
    cols, tw, th, gap = 3, 640, 360, 12
    rows = -(-len(doc) // cols)
    sheet = fitz.open().new_page(width=cols * (tw + gap) + gap, height=rows * (th + gap) + gap)
    for i in range(len(doc)):
        x, y = gap + i % cols * (tw + gap), gap + i // cols * (th + gap)
        sheet.show_pdf_page(fitz.Rect(x, y, x + tw, y + th), doc, i)
    sheet.get_pixmap().save(out / "sheet.png")
    print(f"{len(doc)} slides -> {out}")


if __name__ == "__main__":
    main()
