---
name: docx-repair
description: "Fix corrupted .docx files that won't open in Word — unpack, repair XML."
---

# DOCX Repair — Common Failure Modes & Fixes

## Step 0 — Triage (always run first)

```python
import zipfile, xml.etree.ElementTree as ET, re

path = "/path/to/file.docx"

with zipfile.ZipFile(path) as z:
    # 1. ZIP integrity
    for item in z.infolist():
        try:
            z.read(item.filename)
        except Exception as e:
            print(f"CORRUPT ENTRY: {item.filename} — {e}")

    # 2. XML well-formedness on critical files
    for f in ["word/document.xml", "word/styles.xml", "[Content_Types].xml",
              "word/settings.xml"]:
        if f in z.namelist():
            try:
                ET.fromstring(z.read(f).decode("utf-8", errors="replace"))
            except ET.ParseError as e:
                print(f"XML ERROR in {f}: {e}")

    # 3. Dangling image relationships
    rels_raw = z.read("word/_rels/document.xml.rels").decode()
    for m in re.finditer(r'Target="(media/[^"]+)"', rels_raw):
        target = "word/" + m.group(1)
        if target not in z.namelist():
            print(f"MISSING IMAGE: {target}")

    # 4. Write protection
    settings = z.read("word/settings.xml").decode()
    if "writeProtection" in settings:
        print("WRITE PROTECTION ACTIVE — will block opening on some Word versions")

    # 5. Newer-namespace attributes (Word 2023/2024 builds)
    doc = z.read("word/document.xml").decode()
    for ns in ["w16du:", "w16sdtfl:", "wp14:"]:
        count = doc.count(ns)
        if count:
            print(f"NEWER NS ATTR: {ns} used {count} times — strip if Word rejects file")

    # 6. Table overflow
    page_w = 11906  # A4; change to 12240 for US Letter
    margins = 1440 * 2
    content_w = page_w - margins
    for m in re.finditer(r'<w:tblW[^>]*w:w="(\d+)"', doc):
        if int(m.group(1)) > content_w:
            print(f"TABLE OVERFLOW: tblW={m.group(1)}, content_w={content_w}")
            break
```

---

## Fix A — Write Protection

**Symptom:** Word opens the file as read-only, or refuses to open entirely.
**Cause:** `<w:writeProtection w:recommended="1"/>` in `word/settings.xml`.

```python
import zipfile, re

def fix_write_protection(src: str, dst: str):
    with zipfile.ZipFile(src) as zin:
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/settings.xml":
                    text = data.decode("utf-8")
                    text = re.sub(r"<w:writeProtection[^/]*/?>", "", text)
                    data = text.encode("utf-8")
                zout.writestr(item, data)
```

---

## Fix B — Strip Newer Namespace Attributes

**Symptom:** "Word experienced an error trying to open the file."
**Cause:** `wp14:anchorId`, `wp14:editId`, `w16du:dateUtc`, `w16sdtfl:attrs`
attributes from Word 365/2019+ on `<w:pPrChange>` / `<w:rPrChange>` elements.
These are on the `mc:Ignorable` list but some Word builds still reject them.

**Fix:** Direct XML string removal (preserves tracked changes, comments, custom XML):

```python
import zipfile, re

def strip_wp14_attrs(src: str, dst: str):
    """Remove wp14:, w16du:, w16sdtfl: attributes from document.xml."""
    with zipfile.ZipFile(src) as zin:
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/document.xml":
                    text = data.decode("utf-8")
                    # Remove wp14:anchorId and wp14:editId
                    text = re.sub(r'\s*wp14:anchorId="[^"]*"', '', text)
                    text = re.sub(r'\s*wp14:editId="[^"]*"', '', text)
                    # Remove w16du:dateUtc and w16sdtfl:attrs
                    text = re.sub(r'\s*w16du:dateUtc="[^"]*"', '', text)
                    text = re.sub(r'\s*w16sdtfl:attrs="[^"]*"', '', text)
                    data = text.encode("utf-8")
                zout.writestr(item, data)
```

---

## Fix C — Table Width Overflow

**Symptom:** Document content overflows the right margin; tables appear too wide.
**Cause:** LibreOffice or hand-edited XML resets `<w:tblW>` to page width instead of content width.

**Content width formula:**
```
content_width = page_width - (left_margin + right_margin)
A4  standard:  11906 - 2880 = 9026 dxa
Letter 1" mar: 12240 - 2880 = 9360 dxa
```

```python
import zipfile, re

def fix_table_overflow(src: str, dst: str, page_w: int = 11906, margins: int = 2880):
    content_w = page_w - margins
    n_fixed = 0
    with zipfile.ZipFile(src) as zin:
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "word/document.xml":
                    text = data.decode("utf-8")
                    def fix_tbl(m):
                        global n_fixed
                        w_val = int(re.search(r'w:w="(\d+)"', m.group(0)).group(1))
                        if w_val != content_w:
                            n_fixed += 1
                            return m.group(0).replace(f'w:w="{w_val}"', f'w:w="{content_w}"')
                        return m.group(0)
                    text = re.sub(r'<w:tblW[^/]*/>', fix_tbl, text)
                    data = text.encode("utf-8")
                zout.writestr(item, data)
    print(f"Fixed {n_fixed} table widths to {content_w} dxa")
```

---

## Fix D — LibreOffice Round-Trip (Full Clean)

**Use when:** Fix A+B+C don't work and file still won't open.
**Effect:** Full regeneration of clean OOXML via LibreOffice.

> Requires `skills/docx/scripts/office/soffice.py` wrapper.

```python
import subprocess, shutil, os

SOFFICE = "/data/.openclaw/workspace/skills/docx/scripts/office/soffice.py"
WORKDIR = "/tmp/lo_repair"

def libreoffice_repair(src: str, dst: str):
    os.makedirs(WORKDIR, exist_ok=True)
    step1 = os.path.join(WORKDIR, "step1_writeprotect.docx")
    step2_odt = os.path.join(WORKDIR, "step2.odt")
    step3_docx = os.path.join(WORKDIR, "step3_clean.docx")

    # Step 1: strip write protection
    fix_write_protection(src, step1)

    # Step 2: DOCX → ODT (LibreOffice normalizes namespaces)
    subprocess.run([
        "python3", SOFFICE,
        "--headless", "--convert-to", "odt", step1, "--outdir", WORKDIR
    ], check=True)

    # Step 3: ODT → DOCX
    subprocess.run([
        "python3", SOFFICE,
        "--headless", "--convert-to", "docx", step2_odt, "--outdir", WORKDIR
    ], check=True)

    # Step 4: fix table overflow (LO resets tblW to page width)
    fix_table_overflow(step3_docx, dst)
```

---

## Standard Repair Pipeline

```python
# File won't open in Word — run in order:
fix_write_protection("input.docx", "/tmp/step1.docx")           # Fix A
strip_wp14_attrs("/tmp/step1.docx", "/tmp/step2.docx")          # Fix B
fix_table_overflow("/tmp/step2.docx", "output_fixed.docx")     # Fix C
# If still failing: Fix D (LibreOffice round-trip)
```

---

## Page Size Reference

| Format      | w:w   | w:h   | Content (1" margins) |
|-------------|-------|-------|----------------------|
| A4          | 11906 | 16838 | 9026                 |
| US Letter   | 12240 | 15840 | 9360                 |
| A3          | 16838 | 23811 | 13958                |

---

## What Each Fix Preserves / Destroys

| Fix | Preserves | May Lose |
|-----|-----------|---------|
| Fix A (write protect) | All content | None |
| Fix B (wp14 strip) | All content, tracked changes | None |
| Fix C (table widths) | All content | None |
| Fix D (LibreOffice) | Text, tables, images | Font metrics, tracked changes, comments, custom XML, SDT controls |