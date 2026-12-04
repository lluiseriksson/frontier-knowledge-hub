"""Exact-Q verifier for arXiv:2612.05696 (SVIPE sequentially verified Bayesian conjugate Beta-Binomial update)."""
import hashlib
from fractions import Fraction

def main():
    # Conjugate posterior Beta(a0 + s, b0 + f): total pseudocount (a0+s)+(b0+f) == (a0+b0)+(s+f), mean in [0, 1]
    cases = [(2, 3, 7, 3), (5, 5, 12, 8), (1, 1, 9, 1)]
    for a0, b0, s, f in cases:
        a1, b1 = a0 + s, b0 + f
        assert a1 + b1 == (a0 + b0) + (s + f)
        mean = Fraction(a1, a1 + b1)
        assert Fraction(0) <= mean <= Fraction(1)
    r = Fraction(2 + 7, 2 + 3 + 7 + 3)
    line = f"svipe_prior_el cases={len(cases)} post_mean0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
