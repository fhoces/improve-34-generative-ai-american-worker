"""Hand-computed test on a small made-up pair of files shaped like occ_level.csv and the OEWS national workbook.
Usage: python3 test/test_chain.py [code folder]. Exit 0 = pass, 1 = fail.

Made-up exposure (GPT-4 beta) and employment, and the answer by hand:
  SOC 11-1011: O*NET 11-1011.00 = 0.60 and 11-1011.03 = 0.30, mean 0.45; 100 workers; exposed at 10% only
  OEWS aggregate 13-1020: O*NET 13-1021.00 = 0.55, 13-1022.00 = 0.65, pooled mean 0.60; 50 workers; exposed
  15-1252 = 0.80, 200 workers, exposed; 15-1253 = 0.05, 350 workers, not exposed at 10%
  43-4051 = 0.50 exactly, 200 workers, exposed ("at least")
  53-7062 has no O*NET rating, 50 workers, unmatched; All Occupations row 1000
  At least 50%: 50 + 200 + 200 = 450 of 1000 = 45.0. At least 10%: 100 + 450 = 550 = 55.0.
"""
import os
import sys
import tempfile

import pandas as pd

code = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "code")
sys.path.insert(0, code)
import chain  # noqa: E402

tmp = tempfile.mkdtemp()
occ = pd.DataFrame({
    "O*NET-SOC Code": ["11-1011.00", "11-1011.03", "13-1021.00", "13-1022.00", "15-1252.00", "15-1253.00", "43-4051.00"],
    "Title": ["a", "b", "c", "d", "e", "f", "g"],
    "dv_rating_alpha": [0.0] * 7,
    "dv_rating_beta": [0.60, 0.30, 0.55, 0.65, 0.80, 0.05, 0.50],
    "dv_rating_gamma": [1.0] * 7,
    "human_rating_alpha": [0.0] * 7,
    "human_rating_beta": [0.1] * 7,
    "human_rating_gamma": [1.0] * 7,
})
occ.to_csv(os.path.join(tmp, "occ_level.csv"), index=False)
rows = [("00-0000", "All Occupations", "total", 1000), ("11-0000", "Management", "major", 100),
        ("11-1000", "Top Executives", "minor", 100), ("11-1010", "Chief Executives", "broad", 100),
        ("11-1011", "Chief Executives", "detailed", 100), ("13-1020", "Buyers", "detailed", 50),
        ("15-1250", "Software", "broad", 550), ("15-1252", "Software Developers", "detailed", 200),
        ("15-1253", "Software QA", "detailed", 350), ("43-4051", "Customer Service", "detailed", 200),
        ("53-7062", "Laborers", "detailed", 50)]
oews = pd.DataFrame(rows, columns=["OCC_CODE", "OCC_TITLE", "O_GROUP", "TOT_EMP"])
oews.insert(0, "AREA", "99")
oews.to_excel(os.path.join(tmp, "oews.xlsx"), index=False)

s = chain.load_settings(os.path.join(code, "settings.json"))
t, total, r = chain.run(os.path.join(tmp, "occ_level.csv"), os.path.join(tmp, "oews.xlsx"), s)
ok = True
for name, got, want in [("main", r["main"], 45.0), ("side", r["side"], 55.0), ("rows", len(t), 6),
                        ("unmatched", int((t["how"] == "unmatched").sum()), 1)]:
    good = abs(got - want) < 1e-9
    ok &= good
    print(f"{'PASS' if good else 'FAIL'}\t{name}\t{got}\t{want}")
sys.exit(0 if ok else 1)
