#!/usr/bin/env python3
"""
docx_repair.py — Fix common .docx failures before opening in Word.

Usage:
    python3 docx_repair.py input.docx output.docx [--page-width 11906] [--margins 2880]

Fixes applied (in order):
  1. Write protection removed
  2. Table overflow corrected (full-page-width → content-width)

For "Word experienced an error" failures (newer namespace issue):
  Run LibreOffice round-trip first (docx→odt→docx), THEN run this script.
"""

import argparse
import re
import sys
import zipfile
import xml.etree.ElementTree as ET


def triage(path: str) -> list[str]:
    issues = []
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()

            # ZIP integrity
            for item in z.infolist():
                try:
                    z.read(item.filename)
                except Exception as e:
                    issues.append(f"CORRUPT_ENTRY:{item.filename}:{e}")

            # XML validity
            for f in ["word/document.xml", "word/styles.xml",
                      "[Content_Types].xml", "word/settings.xml"]:
                if f in names:
                    try:
                        ET.fromstring(z.read(f).decode("utf-8", errors="replace"))
                    except ET.ParseError as e:
                        issues.append(f"XML_ERROR:{f}:{e}")

            # Dangling images
            rels = z.read("word/_rels/document.xml.rels").decode()
            for m in re.finditer(r'Target="(media/[^"]+)"', rels):
                target = "word/" + m.group(1)
                if target not in names:
                    issues.append(f"MISSING_IMAGE:{target}")

            # Write protection
            settings = z.read("word/settings.xml").decode()
            if "writeProtection" in settings:
                issues.append("WRITE_PROTECTION")

            # Newer namespaces
            doc = z.read("word/document.xml").decode()
            for ns in ["w16du:", "w16sdtfl:"]:
                if doc.count(ns):
                    issues.append(f"NEWER_NS:{ns}:{doc.count(ns)}")

            # Table overflow (detect page size dynamically)
            m = re.search(r'<w:pgSz[^>]*w:w="(\d+)"', doc)
            page_w = int(m.group(1)) if m else 11906
            m = re.search(r'<w:pgMar[^>]*w:left="(\d+)"[^>]*w:right="(\d+)"', doc)
            if m:
                content_w = page_w - int(m.group(1)) - int(m.group(2))
            else:
                content_w = page_w - 2880  # default 1" margins
            for match in re.finditer(r'<w:tblW[^>]*w:w="(\d+)"', doc):
                if int(match.group(1)) > content_w:
                    issues.append(f"TABLE_OVERFLOW:tblW={match.group(1)},content_w={content_w}")
                    break

    except zipfile.BadZipFile as e:
        issues.append(f"BAD_ZIP:{e}")

    return issues


def repair(src: str, dst: str, page_w: int = None, margins: int = None) -> dict:
    stats = {"write_protection": False, "tables_fixed": 0, "content_w": None}

    with zipfile.ZipFile(src) as zin:
        # Auto-detect page size if not provided
        doc_raw = zin.read("word/document.xml").decode("utf-8")
        if page_w is None:
            m = re.search(r'<w:pgSz[^>]*w:w="(\d+)"', doc_raw)
            page_w = int(m.group(1)) if m else 11906
        if margins is None:
            m = re.search(r'<w:pgMar[^>]*w:left="(\d+)"[^>]*w:right="(\d+)"', doc_raw)
            margins = int(m.group(1)) + int(m.group(2)) if m else 2880
        content_w = page_w - margins
        stats["content_w"] = content_w

        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)

                if item.filename == "word/settings.xml":
                    text = data.decode("utf-8")
                    if "writeProtection" in text:
                        text = re.sub(r"<w:writeProtection[^/]*/?>", "", text)
                        stats["write_protection"] = True
                    data = text.encode("utf-8")

                elif item.filename == "word/document.xml":
                    text = data.decode("utf-8")
                    # Fix table widths that exceed content width
                    def fix_tblW(m):
                        w = int(re.search(r'w:w="(\d+)"', m.group(0)).group(1))
                        if w > content_w:
                            stats["tables_fixed"] += 1
                            return m.group(0).replace(f'w:w="{w}"', f'w:w="{content_w}"')
                        return m.group(0)

                    text = re.sub(r'<w:tblW[^/]*/>', fix_tblW, text)
                    data = text.encode("utf-8")

                zout.writestr(item, data)

    return stats


def main():
    parser = argparse.ArgumentParser(description="Repair common .docx failures")
    parser.add_argument("input", help="Source .docx path")
    parser.add_argument("output", help="Output .docx path")
    parser.add_argument("--page-width", type=int, default=None,
                        help="Page width in dxa (auto-detected if omitted)")
    parser.add_argument("--margins", type=int, default=None,
                        help="Total horizontal margins in dxa (auto-detected if omitted)")
    parser.add_argument("--triage-only", action="store_true",
                        help="Only report issues, do not repair")
    args = parser.parse_args()

    print(f"Triaging: {args.input}")
    issues = triage(args.input)
    if issues:
        print("Issues found:")
        for issue in issues:
            print(f"  • {issue}")
    else:
        print("  No issues detected.")

    if args.triage_only:
        return

    print(f"\nRepairing → {args.output}")
    stats = repair(args.input, args.output, args.page_width, args.margins)
    print(f"  Write protection removed: {stats['write_protection']}")
    print(f"  Table widths fixed: {stats['tables_fixed']} (capped to {stats['content_w']} dxa)")
    print("Done.")


if __name__ == "__main__":
    main()
