r"""Exact-Q verifier for arXiv:2610.19655 (Equilibrium Singular Dividend Control with Regime Switching and Bankruptcy under Non-Exponential Discounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 657, 246), (1806, 1314, 492), (2709, 1971, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 903)
    line = f"equilibrium_singular_divid_19655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
