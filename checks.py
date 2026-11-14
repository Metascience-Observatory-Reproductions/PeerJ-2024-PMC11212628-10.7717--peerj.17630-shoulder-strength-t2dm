"""Consistency checks on Data S1 and the paper's Tables 2 and 3 that need no generator
(except check 8, which compares the sheet with the plain standard-normal stream).
Run: python checks.py"""
import csv
import math

import numpy as np
from scipy import stats

from replay import CUTS, JRS, NORMAL_COLS, STRENGTH, DATA

rows = list(csv.DictReader(open(DATA, newline="", encoding="utf-8")))
DM, AS = rows[:86], rows[86:]


def col(h, part=None):
    sel = rows if part is None else part
    return np.array([float(r[h]) for r in sel if r[h] != "N/A"])


# printed Table 2 / Table 3 summary values: column -> (DM mean, DM sd, control mean, control sd)
PRINTED = dict(NORMAL_COLS)
for name, *p in STRENGTH:
    PRINTED["Isometric Muscle Strength " + name] = tuple(p)
for name, *p in JRS:
    PRINTED["Shoulder Joint Reposition Sense " + name] = tuple(p)
DECIMALS = 2

print("1. Printed means and SDs against the spreadsheet's own means and SDs")
n_mean = n_sd = n_pairs = 0
zs = []
for h, (m1, s1, m2, s2) in PRINTED.items():
    for part, m, s in ((DM, m1, s1), (AS, m2, s2)):
        x = col(h, part)
        n_pairs += 1
        n_mean += round(x.mean(), DECIMALS) == m
        n_sd += round(x.std(ddof=1), DECIMALS) == s
        zs.append((x.mean() - m) / (s / math.sqrt(86)))
dur = col("Duration of Diabetes")
print(f"   {n_pairs} group-by-column pairs; sample mean rounds to the printed mean in {n_mean}, "
      f"sample SD to the printed SD in {n_sd}")
print(f"   (sample mean - printed mean)/(printed SD/sqrt(86)): mean {np.mean(zs):+.2f}, SD {np.std(zs, ddof=1):.2f} "
      f"(values near 0 and 1 are what draws from normal(printed mean, printed SD) give)")
print(f"   Duration of Diabetes: printed 6.5 +- 3.2; sheet mean {dur.mean():.2f}, SD {dur.std(ddof=1):.2f}")

print("2. Table 2 counts against the spreadsheet's counts")
table2 = {"Gender": ("Male", (46, 40)), "Smoking Status": ("Smoker", (18, 12)),
          "Family History of Diabetes": ("Yes", (58, 32))}
for h, (lab, printed) in table2.items():
    got = (sum(r[h] == lab for r in DM), sum(r[h] == lab for r in AS))
    print(f"   {h} = {lab}: printed DM/control {printed[0]}/{printed[1]}; spreadsheet {got[0]}/{got[1]}"
          f"; overall {got[0] + got[1]} of 172 = {(got[0] + got[1]) / 172:.3f}")

print("3. Table 3 'Mean difference', 'Standard error' and 'Cohens-d' against the printed means and SDs")
MD = [10.44, 8.67, 5.55, 5.65, 5.55, None, 3.36, 3.56, 6.12, 5.34,
      1.01, 1.05, 2.07, 1.98, 1.89, 1.78, 1.89, 2.01, 1.89, 1.71]
SE = [1.42, 1.32, 1.61, 1.71, 1.33, None, 1.09, 1.45, 1.45, 1.34,
      .13, .18, .18, .16, .16, .15, .13, .14, .15, .16]
CD = [7.37, 6.54, 4.11, 4.34, 4.17, None, 3.11, 3.87, 4.14, 3.67,
      3.67, 3.87, 4.56, 4.63, 3.33, 3.87, 3.66, 3.26, 2.89, 3.12]
names = [k for k in PRINTED if k.startswith(("Isometric", "Shoulder"))]
n_md = n_se = n_d = tot = 0
for h, md, se, cd in zip(names, MD, SE, CD):
    m1, s1, m2, s2 = PRINTED[h]
    diff, sec = m1 - m2, math.sqrt(s1 ** 2 / 86 + s2 ** 2 / 86)
    d = diff / math.sqrt((s1 ** 2 + s2 ** 2) / 2)
    if md is None:
        print(f"   {h[-34:]:>34}: printed mean difference/SE/d blank; from printed means {diff:.2f}, SE {sec:.2f}, d {d:.2f}")
        continue
    tot += 1
    n_md += abs(diff - md) < 0.006
    n_se += abs(sec - se) < 0.006
    n_d += abs(d - cd) < 0.006
print(f"   of {tot} rows with printed values: mean difference equals (DM mean - control mean) in {n_md}; "
      f"standard error equals sqrt(sd1^2/86 + sd2^2/86) in {n_se}; Cohen's d equals the pooled-SD value in {n_d}")
h = names[0]; m1, s1, m2, s2 = PRINTED[h]
print(f"   example, Flexion Dominant: printed difference {MD[0]}, SE {SE[0]}, d {CD[0]}; "
      f"computed {m1 - m2:.2f}, {math.sqrt(s1**2/86 + s2**2/86):.2f}, {(m1 - m2) / math.sqrt((s1**2 + s2**2) / 2):.2f}")
h = names[1]; m1, s1, m2, s2 = PRINTED[h]
print(f"   example, Flexion NonDominant: printed difference {MD[1]}; printed means give {m1 - m2:.2f}")

print("4. Table 2 p-values recomputed from the printed summary values")
for h, p in (("Age", "0.383"), ("BMI", "<0.001"), ("HbA1c Levels", "<0.001"), ("Physical Activity", "<0.001")):
    m1, s1, m2, s2 = PRINTED[h]
    t = stats.ttest_ind_from_stats(m1, s1, 86, m2, s2, 86, equal_var=True)
    ts = stats.ttest_ind(col(h, DM), col(h, AS))
    print(f"   {h}: printed p {p}; t-test from printed means/SDs p = {t.pvalue:.3g}; t-test on the spreadsheet rows p = {ts.pvalue:.3g}")
for h, (lab, printed) in table2.items():
    tab = [[printed[0], 86 - printed[0]], [printed[1], 86 - printed[1]]]
    chi = stats.chi2_contingency(tab, correction=False)
    print(f"   {h}: chi-square on printed counts {tab} p = {chi[1]:.3g}")
print("   (printed p: Gender 0.296, Smoking 0.235, Family history < 0.001)")

print("5. Correlations between strength and joint reposition sense in the DM group (n = 86)")
S = [h for h in PRINTED if h.startswith("Isometric")]
J = [h for h in PRINTED if h.startswith("Shoulder")]
R = np.array([[stats.pearsonr(col(s, DM), col(j, DM))[0] for j in J] for s in S])
Pm = np.array([[stats.pearsonr(col(s, DM), col(j, DM))[1] for j in J] for s in S])
same = [R[i, i] for i in range(10)]
print(f"   all 100 strength x JRS pairs: r from {R.min():.2f} to {R.max():.2f}; p < 0.05 in {(Pm < .05).sum()}, p < 0.001 in {(Pm < .001).sum()}")
print(f"   the 10 same-movement pairs (e.g. Flexion Dominant strength vs Flexion Dominant JRS): r from {min(same):.2f} to {max(same):.2f}")
print("   the paper reports r from -0.12 to -0.49, all p < 0.001 (Results, Fig. 3)")
allc = [h for h in PRINTED] + ["Duration of Diabetes"]
big = 0; npair = 0
for i, a in enumerate(allc):
    for b in allc[i + 1:]:
        x, y = col(a, DM), col(b, DM)
        npair += 1
        big += abs(stats.pearsonr(x, y)[0]) > 0.3
print(f"   across all {npair} pairs of numeric columns within the 86 DM rows: {big} have |r| > 0.3")

print("6. Cut-off evidence for the three categorical columns")
for h, (pos, neg, cut) in CUTS.items():
    k = sum(r[h] == pos for r in rows)
    lg = (math.lgamma(173) - math.lgamma(k + 1) - math.lgamma(173 - k)) / math.log(10)
    print(f"   {h}: {k} of 172 are '{pos}'; for unrelated labels the chance that all {k} fall below every other "
          f"label's draw is 1 in C(172,{k}) = 10^{lg:.0f}")

print("7. Duration of Diabetes")
z = np.random.RandomState(0).standard_normal(736)[650:736]
draw = 6.5 + 3.2 * z
print(f"   6.5 + 3.2 z is negative in {(draw < 0).sum()} of 86 rows (rows {[int(i) + 2 for i in np.where(draw < 0)[0]]}); "
      f"the sheet holds abs() there; smallest sheet value {dur.min():.4f}")
print(f"   control rows are 'N/A': {all(r['Duration of Diabetes'] == 'N/A' for r in AS)}")

print("8. Position of each block in the plain standard-normal stream of seed 0")
zz = np.random.RandomState(0).standard_normal(5000)
layout = [("Age", 0), ("BMI", 306), ("HbA1c Levels", 478), ("Physical Activity", 866)]
start = 1174
for h in S + J:
    layout.append((h, start))
    start += 172
ok = 0
for h, off in layout:
    m1, s1, m2, s2 = PRINTED[h]
    g = np.concatenate([m1 + s1 * zz[off:off + 86], m2 + s2 * zz[off + 86:off + 172]])
    ok += np.allclose(g, col(h), rtol=0, atol=1e-9)
g = np.abs(6.5 + 3.2 * zz[650:736])
dd = np.allclose(g, col("Duration of Diabetes"), rtol=0, atol=1e-9)
print(f"   {ok} of {len(layout)} numeric columns sit at their offset (Age 0, BMI 306, HbA1c 478, Physical Activity 866, "
      f"strength and JRS columns from 1174 in steps of 172 up to {start - 172}); Duration at 650: {dd}")
print("   gaps between blocks: 172-305 (Gender), 736-865 (Smoking Status), 1038-1173 (Family History)")

print("9. Precision of the stored values")
dec = []
for r in rows:
    for h in PRINTED:
        s = r[h]
        dec.append(len(s.split(".")[1]) if "." in s else 0)
dec = np.array(dec)
print(f"   {len(dec)} numeric cells (excluding Duration); decimals per cell: min {dec.min()}, median {int(np.median(dec))}, max {dec.max()}; "
      f"cells with 10 or more decimals: {(dec >= 10).sum()}")
print(f"   smallest and largest Age: {col('Age').min():.1f} and {col('Age').max():.1f} years; "
      f"Physical Activity below 0.1 h/week in {(col('Physical Activity') < 0.1).sum()} rows")
