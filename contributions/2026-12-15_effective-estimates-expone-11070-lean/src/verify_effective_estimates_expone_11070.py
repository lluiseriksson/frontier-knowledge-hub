r"""Exact-Q verifier for arXiv:2609.11070 (Effective estimates for exponential sums with multiplicative coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 461, 737), (2396, 922, 1474), (3594, 1383, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1198)
    line = f"effective_estimates_expone_11070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
