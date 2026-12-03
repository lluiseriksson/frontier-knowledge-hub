"""Exact-Q audit for arXiv:2612.02090 (David Azriel, Yosef Rinott, Martin Posch):
Information Borrowing by the Benjamini-Hochberg Procedure in Basket Trials:
exact rational verification of BH adaptive step-up threshold borrowing vs Bonferroni:
for m basket-trial arms at FDR level q, Bonferroni tests EVERY p-value at q / m, whereas
BH tests sorted p_(k) against (k / m) * q >= q / m (strictly larger for all k >= 2!),
so strong efficacy in other baskets (lowering earlier p-values) lifts the effective threshold
for borderline arms by up to factor m (automatic information borrowing)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact BH vs Bonferroni step-up thresholds on m = 5 basket arms at q = 1/10:
    m, q = 5, Fraction(1, 10)
    bonf = q / m  # 1/50 = 0.02
    bh_thresh = [Fraction(k, m) * q for k in range(1, m + 1)]
    assert bh_thresh[0] == bonf
    for k in range(1, m):
        assert bh_thresh[k] > bonf
    # Concrete borrowing witness: p-values [0.005, 0.008, 0.012, 0.070, 0.500]:
    # Bonferroni rejects 3 arms (< 0.02); BH rejects 4 arms (p_(4) = 0.070 <= 0.080 = 4/5 * 0.10!)
    pvals = [Fraction(5, 1000), Fraction(8, 1000), Fraction(12, 1000), Fraction(70, 1000), Fraction(500, 1000)]
    rej_bonf = sum(1 for p in pvals if p <= bonf)
    rej_bh = max((k + 1 for k, p in enumerate(pvals) if p <= bh_thresh[k]), default=0)
    assert rej_bonf == 3 and rej_bh == 4 and rej_bh > rej_bonf
    checks.append("bh_basket_borrow:thresh_dom=4/4,rej_4_vs_3=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BH_BASKET_BORROW:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
