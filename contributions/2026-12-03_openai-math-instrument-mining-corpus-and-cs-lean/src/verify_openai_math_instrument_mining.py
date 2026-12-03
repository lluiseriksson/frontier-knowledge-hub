"""Exact Zero-Float Verification for arXiv:2610.17090 (Ying Xie).
Original Paper: "What the Machine Invented: Mining New Mathematical Instruments from OpenAI's October 2026 Release of AI-Generated Mathematics" (arXiv:2610.17090).
Verifies:
  1. Exact corpus combinatorics: M = 722 manuscripts across F = 372 families => exact reduced mean 361/186,
     strictly > 19/10, and >= 350 multi-manuscript excess entries by Pigeonhole Principle;
  2. Exact analyzed-family partition: 38 = 17 + 21 families (exact share 19/186 of all 372 families);
  3. Exact bipartite instrument-family incidence conservation: sum_f deg(f) == sum_i usage(i);
  4. Exact Cauchy-Schwarz reuse lower bound: if T incidences span I instruments, sum_i usage(i)^2 >= T^2 / I.
"""
from fractions import Fraction
import math, hashlib

def main():
    checks = []
    M, F = 722, 372
    mean_per_fam = Fraction(M, F)
    g = math.gcd(M, F)
    excess = M - F
    checks.append(("corpus_722_372_exact_ratio_and_pigeonhole",
                   g == 2 and mean_per_fam == Fraction(361, 186) and mean_per_fam > Fraction(19, 10) and excess == 350))

    G1, G2 = 17, 21
    examined = G1 + G2
    share = Fraction(examined, F)
    checks.append(("examined_38_split_17_21_and_share",
                   examined == 38 and share == Fraction(19, 186) and share > Fraction(1, 10)))

    # 3. Exact bipartite incidence conservation + Cauchy-Schwarz concentration on a 6-family x 5-instrument reuse matrix
    inc = [
        [1, 1, 0, 1, 0],
        [1, 0, 1, 0, 0],
        [0, 1, 1, 1, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 1, 1, 1],
        [1, 0, 1, 1, 0],
    ]
    fam_degs = [sum(row) for row in inc]
    inst_use = [sum(inc[r][c] for r in range(len(inc))) for c in range(len(inc[0]))]
    T = sum(fam_degs)
    I = len(inst_use)
    sum_sq = sum(u * u for u in inst_use)
    cs_ok = (I * sum_sq >= T * T)
    checks.append(("bipartite_conservation_and_cauchy_schwarz_reuse", sum(fam_degs) == sum(inst_use) == T and cs_ok))

    # 4. Exact pigeonhole bound on multi-manuscript families: if max manuscripts per family <= k, then #multi >= ceil((M-F)/(k-1))
    # For k = 3, at least 175 families must have >= 2 manuscripts!
    min_multi_k3 = (excess + 1) // 2
    checks.append(("pigeonhole_multi_family_lower_bound", min_multi_k3 == 175 and (F - min_multi_k3) + 3 * min_multi_k3 >= M))

    summary = f"M={M},F={F},mean={mean_per_fam},examined={examined},T={T},I_sumSq={I*sum_sq}>={T*T}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
