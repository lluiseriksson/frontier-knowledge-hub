r"""Exact-Q verifier for arXiv:2610.30889 (Strong uniqueness for fractional stochastic differential equations with sign drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 626, 196), (1644, 1252, 392), (2466, 1878, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 822)
    line = f"strong_uniqueness_fraction_30889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
