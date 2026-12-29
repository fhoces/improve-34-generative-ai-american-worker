"""One command: python3 code/run_all.py <inputs folder> [out folder]. Writes the main and side numbers, checks and diagnostics."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain  # noqa: E402

if len(sys.argv) < 2:
    sys.exit("usage: python3 code/run_all.py <inputs folder> [out folder]")
inp = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
exp_path = os.path.join(inp, "eloundou", "occ_level.csv")
oews_path = os.path.join(inp, "bls", "national_M2022_dl.xlsx")
for p in (exp_path, oews_path):
    if not os.path.exists(p):
        sys.exit(f"stop: input missing: {os.path.relpath(p, inp)} (see inputs/SOURCES.tsv)")
os.makedirs(out, exist_ok=True)
s = chain.load_settings()
t, total, r = chain.run(exp_path, oews_path, s)

lines = []
def check(name, ok, a, b):
    lines.append(f"{'PASS' if ok else 'FAIL'}\t{name}\t{a}\t{b}")

# checks of the chain
check("each OEWS detailed code once", t["soc"].is_unique, int(t["soc"].duplicated().sum()), 0)
det_sum = float(t["emp"].sum())
check("detailed employment within 1 percent of the All Occupations row", abs(det_sum / total - 1) < 0.01, f"{det_sum:.0f}", f"{total:.0f}")
cov = float(t.loc[t["exposure"].notna(), "emp"].sum()) / total
check("matched employment at least 90 percent of all workers", cov >= 0.90, f"{100*cov:.2f}", "90.00")
# results against the printed words (match rule frozen in log/frozen.txt)
main, side = r["main"], r["side"]
check("MAIN: share with at least 50% of tasks exposed lies in (30.0, 35.0)", 30.0 < main < 35.0, f"{main:.2f}", "more than 30%")
check("SIDE: share with at least 10% of tasks exposed within 4% of 85 and rounds to 85", abs(side / 85 - 1) <= 0.04 and round(side) == 85,
      f"{side:.2f}", "some 85%")
with open(os.path.join(out, "checks.txt"), "w") as f:
    f.write("result\tcheck\tours\ttarget\n" + "\n".join(lines) + "\n")

with open(os.path.join(out, "results.txt"), "w") as f:
    f.write(f"main_share_pct\t{main:.4f}\nside_share_pct\t{side:.4f}\ncoverage_pct\t{100*cov:.4f}\n")
    f.write(f"oews_detailed_rows\t{len(t)}\n")
    for k, v in t["how"].value_counts().items():
        f.write(f"rows_{k.replace(' ', '_')}\t{v}\n")

# diagnostics declared in log/frozen.txt, never the result
diag = []
for name, change in [("human ratings, beta", {"rater": "human"}), ("strict more than 0.50", {"comparison": ">"}),
                     ("denominator = matched employment", {"denominator": "matched"})]:
    s2 = dict(s, **change)
    _, _, r2 = chain.run(exp_path, oews_path, s2)
    diag.append(f"{name}\t{r2['main']:.4f}\t{r2['side']:.4f}")
diag.append(f"occupations counted unweighted\t{chain.share(t, total, s['threshold_main'], s, weight=False):.4f}\t"
            f"{chain.share(t, total, s['threshold_side'], s, weight=False):.4f}")
with open(os.path.join(out, "diagnostics.txt"), "w") as f:
    f.write("DIAGNOSTICS ONLY (declared before the result in log/frozen.txt)\nvariant\tmain_pct\tside_pct\n" + "\n".join(diag) + "\n")
t.to_csv(os.path.join(out, "occupations_matched.csv"), index=False)
print(open(os.path.join(out, "checks.txt")).read())
