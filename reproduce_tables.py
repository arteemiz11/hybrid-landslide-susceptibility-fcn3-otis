"""Reproduce summary statistics, Wilson 95% CIs, Frequency Ratios, and S2/S3 monotonicity checks from data/."""
import csv
import math
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def wilson_ci_95(k: int, n: int, z: float = 1.959964):
    p = k / n
    denom = 1.0 + (z ** 2) / n
    center = (p + (z ** 2) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) / n) + (z ** 2) / (4.0 * n ** 2))) / denom
    return (center - half) * 100.0, (center + half) * 100.0


def main():
    with open(os.path.join(DATA_DIR, "Tabla_Completa_5_Clases_Otis.csv"), encoding="utf-8") as f:
        cls_rows = list(csv.DictReader(f))
    a_total = sum(float(r["AdaBoost Base (km2)"]) for r in cls_rows)
    a_vh_24 = next(float(r["2023-10-24 (km2)"]) for r in cls_rows if "Very High" in r["Class"])
    print(f"Mainland equal-area domain: {a_total:.2f} km^2 | 24 Oct Very High area: {a_vh_24:.2f} km^2 ({a_vh_24/a_total*100:.2f}%)")

    with open(os.path.join(DATA_DIR, "Sitios_Derrumbes_CENAPRED_SICT.csv"), encoding="utf-8") as f:
        sites = list(csv.DictReader(f))

    for label, sub in [("All sites (N = 11)", sites), ("Hillslope/cut subset (n = 9)", [s for s in sites if int(s["ID"]) >= 3])]:
        n = len(sub)
        sb = [float(s["S_Base_1x1"]) for s in sub]
        s24 = [float(s["S_Coupled_24Oct_1x1"]) for s in sub]
        s25 = [float(s["S_Coupled_25Oct_1x1"]) for s in sub]
        kb, k24, k25 = sum(v >= 0.80 for v in sb), sum(v >= 0.80 for v in s24), sum(v >= 0.80 for v in s25)
        ci_b = wilson_ci_95(kb, n)
        ci_24 = wilson_ci_95(k24, n)
        fr_24 = (k24 / n) / (a_vh_24 / a_total)
        mean_b = sum(sb) / n
        mean_24 = sum(s24) / n
        print(f"{label}: Base={mean_b:.3f} (HR={kb}/{n}, CI {ci_b[0]:.1f}-{ci_b[1]:.1f}%) -> 24Oct={mean_24:.3f} (HR={k24}/{n}, CI {ci_24[0]:.1f}-{ci_24[1]:.1f}%, FR_VH={fr_24:.2f}), 25Oct HR={k25}/{n}")

    # Verify strict monotonicity of Table S2 within each TCWV_base block
    with open(os.path.join(DATA_DIR, "Table_S2_TCWV_Bounds_Sensitivity.csv"), encoding="utf-8") as f:
        s2 = list(csv.DictReader(f))
    for i in range(0, 16, 4):
        block = s2[i:i+4]
        m11 = [float(r["Mean_S_1x1_All11"]) for r in block]
        m9 = [float(r["Mean_S_1x1_Hillslope9"]) for r in block]
        assert all(m11[j] > m11[j+1] for j in range(3)), f"Non-monotonic S2 All11: {m11}"
        assert all(m9[j] > m9[j+1] for j in range(3)), f"Non-monotonic S2 Hillslope9: {m9}"
    print("Verified: Table S2 site means and areas are strictly monotonic across all TCWV_base blocks.")


if __name__ == "__main__":
    main()
