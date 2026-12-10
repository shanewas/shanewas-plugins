#!/usr/bin/env python3
"""Regression corpus runner: every rejected draft must flag, every
approved final must stay silent on the human-perspective issues.
Usage: python scripts/run_regression.py [tests/corpus.json]"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from detect_slop import SlopDetector

def main():
    corpus_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "tests" / "corpus.json"
    corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
    hp = set(corpus["human_perspective_issues"])
    fails = 0
    for case in corpus["cases"]:
        f = corpus_path.parent / case["file"]
        r = SlopDetector(str(f), venue=case.get("venue", "generic")).analyze()
        flagged = {x["issue"] for x in r["findings"]["structure"]} & hp
        missing = set(case["must_flag"]) - flagged
        extra = flagged - set(case["must_flag"]) if case["verdict"] == "approved" else set()
        ok = not missing and not extra
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'} {case['file']} ({case['verdict']}, {case.get('venue')}) "
              f"score={r['score']} flagged={sorted(flagged)}"
              + (f" missing={sorted(missing)}" if missing else "")
              + (f" extra={sorted(extra)}" if extra else ""))
    print(f"\n{len(corpus['cases']) - fails}/{len(corpus['cases'])} corpus cases pass")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
