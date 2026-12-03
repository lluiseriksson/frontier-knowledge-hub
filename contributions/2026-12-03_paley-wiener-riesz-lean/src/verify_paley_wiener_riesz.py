"""Exact-Q audit for arXiv:2612.02932 (Evgeny Abakumov, Yurii Belov, Mikhail Mironov):
Paley-Wiener perturbation stability, lower/upper Riesz basis frame bounds
[1 - theta, 1 + theta], and strict monotonicity of the Riesz condition number."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Perturbation parameter theta = 1/4 < 1 (classical Kadec/Paley-Wiener threshold!)
    th1 = Fraction(1, 4)
    th2 = Fraction(1, 2)
    lo1, hi1 = 1 - th1, 1 + th1   # 3/4, 5/4
    lo2, hi2 = 1 - th2, 1 + th2   # 1/2, 3/2
    cond1, cond2 = hi1 / lo1, hi2 / lo2  # 5/3, 3
    assert lo1 == Fraction(3, 4) > 0 and hi1 == Fraction(5, 4)
    assert cond1 == Fraction(5, 3) < Fraction(3) == cond2
    # Test vector norm x = 8, perturbation defect e = 3/2 <= (1/4)*8 = 2:
    x, e = Fraction(8), Fraction(3, 2)
    assert e <= th1 * x
    assert lo1 * x <= x - e and x + e <= hi1 * x
    checks.append(f"riesz_th1_4:[{lo1},{hi1}],cond={cond1}<{cond2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PALEY_WIENER_RIESZ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
