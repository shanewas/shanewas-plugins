# Creating Unicode PDFs with fpdf2 (Japanese + Bengali)

When generating PDFs that contain Japanese (CJK) and Bengali text together, fpdf2's default fonts (Helvetica, Times, Courier) only support Latin-1 characters. Unicode text causes `FPDFUnicodeEncodingException`.

## Solution: Use a Unicode Font

### Available Fonts on This VPS

| Font | Path | Supports | Notes |
|------|------|----------|-------|
| **DroidSansFallbackFull** | `/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf` | Japanese ✅, Bengali ✅, Latin ✅ | Best single-font option for CJK+BN |
| IPA Gothic | `/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf` | Japanese ✅, Bengali ❌, Latin ✅ | Japanese only |

### Recipe

```python
from fpdf import FPDF

FONT_PATH = "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf"

pdf = FPDF()
pdf.add_font("DroidSans", "", FONT_PATH)
pdf.set_font("DroidSans", "", 12)
pdf.add_page()
pdf.cell(0, 10, "日本語 + বাংলা + English — all in one PDF")
pdf.output("/root/.hermes/document_cache/output.pdf")
```

### Deprecation Warnings

fpdf2 v2.5+ generates deprecation warnings for:
- `uni=True` in `add_font()` — this parameter is deprecated; remove it
- `ln=1` in `cell()` — use `new_x=XPos.LMARGIN, new_y=YPos.NEXT` instead

These are non-fatal. The PDF still renders correctly.

### Pitfalls

- **Missing glyph warnings** are normal for subset-embedded fonts. fpdf2 embeds only the glyphs used; the warning lists characters not in the font's embeddable subset. The PDF renders fine.
- **Bold variant:** Most fallback fonts lack a distinct bold weight. Adding the same font path as "bold" works (no crash) but produces identical weight. For visual bold, use a larger font size or a different color.
- **Bangla glyphs in IPA Gothic:** IPA Gothic does NOT include Bengali characters. Only DroidSansFallbackFull (or a Noto Sans Bengali + CJK combo) works.
- **File path must be absolute** when registering with `add_font()`. Relative paths are not resolved relative to the script's cwd.

### Table Generation with IPA Gothic (Japanese Only)

For Japanese-only PDFs (no Bengali needed), IPA Gothic is the right choice:

```python
from fpdf import FPDF

pdf = FPDF()
pdf.add_font("IPAG", "", "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf")
# NO bold variant needed — use regular with larger size for headings
pdf.set_font("IPAG", "", 9)

def data_row(q, ans, word, reading, meaning, w):
    pdf.set_font("IPAG", "", 9)
    if pdf.get_y() > 260:  # Page break detection
        pdf.add_page()
        # Re-draw header on new page if needed
    pdf.cell(w[0], 6, str(q), border=1, align="C")
    pdf.cell(w[1], 6, str(ans), border=1, align="C")
    pdf.cell(w[2], 6, word, border=1, align="C")
    pdf.cell(w[3], 6, reading, border=1, align="C")
    pdf.cell(w[4], 6, meaning, border=1, align="L")
    pdf.ln()
```

Key technique: use `if pdf.get_y() > 260` before each row to detect page overflow during table generation. The number depends on your y-margin (`pdf.b_margin` defaults to ~20mm, A4 is 297mm, so 297-20=277; leave buffer).

### PDF → PNG Fallback for Discord Delivery

Discord bots have unreliable PDF attachment delivery. When sending JLPT study materials to Discord users:

1. **Try PDF first** in `/root/.hermes/document_cache/`
2. **If user can't see/download it**, convert pages to PNG and send as images:

```bash
# Convert each PDF page to a PNG image
pdftoppm -png -r 200 input.pdf /tmp/output-prefix
# Creates: output-prefix-1.png, output-prefix-2.png, etc.

# Alternative with ImageMagick
convert -density 200 input.pdf output-page.png
# Creates: output-page-1.png, output-page-2.png, etc.
```

Then send each page separately as a MEDIA: attachment. Images always render natively in Discord.

### Full Session Example: JLPT N3 Answer Key

Worked example (a Bengali-speaking JLPT N3 student):
1. PDF created with IPA Gothic, 4 pages, table layout with Q/Ans/Kanji/Reading/Meaning columns
2. First delivery failed because file was at `/root/` (not a safe directory) — **always use `/root/.hermes/document_cache/`**
3. Second delivery (after moving to right dir) still invisible to user — Discord PDF rendering unreliable
4. Fallback: `pdftoppm -png -r 200 input.pdf /root/.hermes/image_cache/n3-page` → 4 PNG images
5. Each image sent as separate MEDIA: → user could view and download

### Verification

```bash
# Extract text from generated PDF
python3 -c "
from pdfminer.high_level import extract_text
text = extract_text('/path/to/output.pdf')
print(text[:500])
"

# Check file is deliverable
python3 ~/.hermes/scripts/verify_file_delivery.py \
  --media-path "/root/.hermes/document_cache/output.pdf"
```

### Use Case from This Session

The learner (Bengali speaker studying JLPT N3) needed a study guide in Japanese+English+Bangla. The PDF was generated with:
- DroidSansFallbackFull.ttf for trilingual text support
- 20 vocabulary words with kanji/hiragana/English/Bangla
- 25 grammar patterns with explanations
- Test structure overview
