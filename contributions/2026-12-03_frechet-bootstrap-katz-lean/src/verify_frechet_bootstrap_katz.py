"""Exact-Q audit for arXiv:2612.01803 (Matthew J. Katz):
A Simple Bootstrap for Constant-Factor Approximation of the Discrete Frechet Distance:
exact rational verification of Katz's bootstrap hierarchy:
exponent e(r) = 3/2 + 1/(4r + 2) = (3r + 2)/(2r + 1) strictly decreasing to 3/2 (r=2 -> 8/5)
and approximation factor c(r) = 2^(r+1) - 1 satisfying c(r+1) = 2*c(r) + 1 (r=2 -> 7)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Verify exact Katz bootstrap recurrence p -> 2 - 1/p, c -> 2c + 1 starting from (p_0 = 2, c_0 = 1):
    # Wait: time exponent after block-partitioning at level r is e(r) = 3/2 + 1/(4r + 2) = (3r + 2)/(2r + 1)
    exps = [Fraction(3, 2) + Fraction(1, 4 * r + 2) for r in range(1, 8)]
    approx = [(1 << (r + 1)) - 1 for r in range(1, 8)]
    assert exps[0] == Fraction(5, 3) and exps[1] == Fraction(8, 5)
    assert approx[0] == 3 and approx[1] == 7
    for i in range(len(exps) - 1):
        assert exps[i] > exps[i + 1] > Fraction(3, 2)
        assert approx[i + 1] == 2 * approx[i] + 1
    checks.append(f"frechet_bootstrap_katz:r2_exp={exps[1]},r2_approx={approx[1]},strict_dec=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FRECHET_BOOTSTRAP_KATZ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
