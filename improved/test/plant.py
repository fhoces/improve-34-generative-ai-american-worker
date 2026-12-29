"""Plant four errors, each in a fresh copy of code/, and check that test_chain.py fails on each. Exit 0 when all are caught."""
import os
import shutil
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
code = os.path.join(os.path.dirname(here), "code")
plants = [
    ("P1 wrong filter: broad rows kept", 'x = d[d["O_GROUP"] == s["oews_group"]]', 'x = d[d["O_GROUP"].isin([s["oews_group"], "broad"])]'),
    ("P2 wrong weight: occupations counted", "def share(table, total, threshold, s, weight=True):", "def share(table, total, threshold, s, weight=False):"),
    ("P3 wrong merge key: five characters", 'o["soc"] = o["onet"].str[:7]', 'o["soc"] = o["onet"].str[:5]'),
    ("P4 wrong aggregation: max within SOC", 'agg = "max" if s["soc_pool"] == "max" else "mean"', 'agg = "max"'),
]
all_caught = True
for name, old, new in plants:
    d = tempfile.mkdtemp()
    c = os.path.join(d, "code")
    shutil.copytree(code, c)
    src = open(os.path.join(c, "chain.py")).read()
    assert old in src, f"plant text not found: {name}"
    open(os.path.join(c, "chain.py"), "w").write(src.replace(old, new))
    rc = subprocess.run([sys.executable, os.path.join(here, "test_chain.py"), c], capture_output=True).returncode
    caught = rc != 0
    all_caught &= caught
    print(f"{'CAUGHT' if caught else 'MISSED'}\t{name}")
sys.exit(0 if all_caught else 1)
