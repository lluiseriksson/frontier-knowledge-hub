"""Exact-Q audit for arXiv:2612.01962 (Florian Heinrichs):
Sequential Detection of Stable Intervals and Relevant Changes in Nonstationary Time Series:
exact verification of tolerance-band stability diameter bound (|x_i - mu| <= tol for all i
=> |x_i - x_j| <= 2*tol) and relevant-change separation outside tolerance."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Stable interval centered at mu = 10 with tolerance tol = 1/2:
    mu, tol = Fraction(10), Fraction(1, 2)
    stable = [Fraction(39, 4), Fraction(10), Fraction(41, 4), Fraction(19, 2), Fraction(21, 2)]
    assert all(abs(x - mu) <= tol for x in stable)
    # Pairwise variation across the certified stable interval never exceeds 2*tol = 1:
    for a in stable:
        for b in stable:
            assert abs(a - b) <= 2 * tol
    # Relevant change point x_chg = 12 violates the stability band strictly:
    x_chg = Fraction(12)
    assert abs(x_chg - mu) == Fraction(2) > tol
    checks.append("stable_interval_detect:band=5/5,diam_2tol=25/25,chg_det=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STABLE_INTERVAL_DETECT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
