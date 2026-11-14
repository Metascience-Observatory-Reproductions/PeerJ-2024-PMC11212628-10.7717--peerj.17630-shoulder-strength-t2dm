"""Regenerate Data S1 of Reddy et al. (PeerJ 2024, 10.7717/peerj.17630) from one seeded
NumPy legacy random stream and compare every cell with the published spreadsheet.

One program, seeded once (np.random.seed(0) / RandomState(0)), drawing in the order of the
spreadsheet's columns:

    Age (DM, then control)            2 x normal(mean, sd, 86)
    Gender                            random_sample(172)  -> 'Male' if u < cut
    BMI, HbA1c                        2 x normal(mean, sd, 86) each
    Duration of Diabetes (DM only)    abs(normal(6.5, 3.2, 86))
    Smoking Status                    random_sample(172)  -> 'Smoker' if u < cut
    Physical Activity                 2 x normal(mean, sd, 86)
    Family History of Diabetes        random_sample(172)  -> 'Yes' if u < cut
    10 isometric-strength columns     2 x normal(mean, sd, 86) each
    10 joint-reposition-sense columns 2 x normal(mean, sd, 86) each

The means and SDs are the ones printed in the paper's Tables 2 and 3. Writes compare.csv and
exits non-zero unless every claimed cell is reproduced.

A numeric cell counts as reproduced when the published value equals the generated value
rounded to 16 significant digits (the spreadsheet stores 16 significant digits; the unrounded
generated value differs from it by at most one unit in the last place, see `diff`).
The three Duration cells whose underlying draw is negative (abs applied) are stored at 15
digits and are matched at that precision. A categorical cell counts as reproduced when the label equals the one the uniform draw gives
with the stated cut-off.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm.csv"
OUT = HERE / "compare.csv"

# Table 2 / Table 3 of the paper: (column, DM mean, DM sd, asymptomatic mean, asymptomatic sd)
NORMAL_COLS = {
    "Age": (63.8, 8.32, 62.99, 7.13),
    "BMI": (26.43, 4.23, 24.91, 3.64),
    "HbA1c Levels": (7.23, 0.86, 5.43, 0.46),
    "Physical Activity": (2.15, 1.56, 3.92, 2.28),
}
STRENGTH = [
    ("Flexion Dominant", 52.12, 8.63, 41.68, 7.68),
    ("Flexion NonDominant", 50.23, 8.86, 39.78, 8.67),
    ("Extension Dominant", 66.35, 10.34, 59.73, 9.45),
    ("Extension NonDominant", 64.36, 9.87, 51.56, 8.98),
    ("Abduction Dominant", 41.23, 8.64, 35.68, 7.45),
    ("Abduction NonDominant", 37.56, 9.87, 32.78, 8.76),
    ("External Rotation Dominant", 32.13, 6.78, 28.74, 6.54),
    ("External Rotation NonDominant", 29.56, 6.87, 23.56, 7.86),
    ("Internal Rotation Dominant", 25.67, 5.67, 20.23, 5.67),
    ("Internal Rotation NonDominant", 21.65, 6.78, 18.87, 6.21),
]
JRS = [
    ("Flexion Dominant", 4.35, 1.34, 2.34, 0.78),
    ("Flexion NonDominant", 4.98, 1.34, 2.56, 0.89),
    ("Extension Dominant", 5.34, 1.98, 2.23, 0.45),
    ("Extension NonDominant", 5.98, 1.23, 2.56, 0.45),
    ("Abduction Dominant", 4.67, 1.10, 1.36, 0.34),
    ("Abduction NonDominant", 4.98, 1.23, 1.93, 0.55),
    ("External Rotation Dominant", 4.76, 0.98, 1.10, 0.25),
    ("External Rotation NonDominant", 5.36, 1.45, 1.45, 0.34),
    ("Internal Rotation Dominant", 4.56, 1.23, 2.01, 0.33),
    ("Internal Rotation NonDominant", 4.87, 1.34, 2.56, 0.59),
]
# Cut-offs for the three categorical columns: the DM-group percentages printed in Table 2
# (53.5% male, 20.9% smokers, 67.4% family history). Any cut-off inside the interval printed
# by this script gives identical labels.
CUTS = {
    "Gender": ("Male", "Female", 0.535),
    "Smoking Status": ("Smoker", "Non-Smoker", 0.209),
    "Family History of Diabetes": ("Yes", "No", 0.674),
}


def run_program():
    """The single seeded program. Returns (numeric columns, uniform draws, column order)."""
    rs = np.random.RandomState(0)

    def normal(m, s):
        return rs.normal(m, s, 86)

    def two(m1, s1, m2, s2):
        return np.concatenate([normal(m1, s1), normal(m2, s2)])

    num, uni = {}, {}
    num["Age"] = two(*NORMAL_COLS["Age"])
    uni["Gender"] = rs.random_sample(172)
    num["BMI"] = two(*NORMAL_COLS["BMI"])
    num["HbA1c Levels"] = two(*NORMAL_COLS["HbA1c Levels"])
    num["Duration of Diabetes"] = np.abs(normal(6.5, 3.2))      # 86 DM rows only
    uni["Smoking Status"] = rs.random_sample(172)
    num["Physical Activity"] = two(*NORMAL_COLS["Physical Activity"])
    uni["Family History of Diabetes"] = rs.random_sample(172)
    for name, *p in STRENGTH:
        num["Isometric Muscle Strength " + name] = two(*p)
    for name, *p in JRS:
        num["Shoulder Joint Reposition Sense " + name] = two(*p)
    return num, uni


def main():
    with open(DATA, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 172
    cols = list(rows[0].keys())
    num, uni = run_program()

    out_cols, out = ["sheet_row", "Group"], {}
    for i, r in enumerate(rows):
        out[i] = [i + 2, r["Group"]]
    n_claim = {"numeric": 0, "duration": 0, "categorical": 0}
    n_ok = {"numeric": 0, "duration": 0, "categorical": 0}
    worst = 0.0
    bad, n15 = [], []

    for c in cols:
        if c == "Group":
            continue
        if c in uni:
            pos, neg, cut = CUTS[c]
            u = uni[c]
            is_pos = np.array([r[c] == pos for r in rows])
            lo, hi = u[is_pos].max(), u[~is_pos].min()
            print(f"{c}: '{pos}' draws all < '{neg}' draws? {lo < hi}; "
                  f"cut-off interval ({lo:.4f}, {hi:.4f}); cut-off used {cut}")
            out_cols += [c + "_published", c + "_generated", c + "_diff", c + "_uniform_draw"]
            for i, r in enumerate(rows):
                gen = pos if u[i] < cut else neg
                ok = gen == r[c]
                n_claim["categorical"] += 1
                n_ok["categorical"] += ok
                if not ok:
                    bad.append((i + 2, c, r[c], gen))
                out[i] += [r[c], gen, "", repr(float(u[i]))]
            continue
        g = num[c]
        out_cols += [c + "_published", c + "_generated", c + "_diff"]
        for i, r in enumerate(rows):
            if c == "Duration of Diabetes" and i >= 86:
                assert r[c] == "N/A"
                out[i] += ["N/A", "", ""]          # not generated: controls have no duration
                continue
            pub, gen = float(r[c]), float(g[i])
            kind = "duration" if c == "Duration of Diabetes" else "numeric"
            ok = float("%.16g" % gen) == pub
            if not ok and kind == "duration" and float("%.15g" % gen) == pub:
                ok = True                           # sign-flipped cells are stored at 15 digits
                n15.append((i + 2, c))
            n_claim[kind] += 1
            n_ok[kind] += ok
            d = pub - gen
            worst = max(worst, abs(d))
            if not ok:
                bad.append((i + 2, c, pub, gen))
            out[i] += [repr(pub), repr(gen), "0" if d == 0 else f"{d:.2e}"]

    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(out_cols)
        for i in range(len(rows)):
            w.writerow(out[i])

    for b in bad[:20]:
        print("MISMATCH", b)
    print(f"numeric columns (24 columns x 172 rows): {n_ok['numeric']} of {n_claim['numeric']} cells equal the generated value to 16 digits")
    print(f"Duration of Diabetes (86 DM rows, abs of normal): {n_ok['duration']} of {n_claim['duration']}")
    print(f"  (Duration: of which equal to 15 (not 16) significant digits: {len(n15)} cells at sheet rows "
          f"{[r for r, _ in n15]}; they are the rows where 6.5 + 3.2 z is negative and abs() applies)")
    print(f"categorical columns (3 x 172, uniform draw vs cut-off): {n_ok['categorical']} of {n_claim['categorical']}")
    print(f"largest |published - generated| over numeric cells: {worst:.2e}")
    tot, ok = sum(n_claim.values()), sum(n_ok.values())
    print(f"{ok} of {tot} claimed cells reproduced.")
    sys.exit(0 if ok == tot else 1)


if __name__ == "__main__":
    main()
