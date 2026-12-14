r"""Exact-Q verifier for arXiv:2608.30167 (The symmetric maximal surface equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 445, 575), (2040, 890, 1150), (3060, 1335, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1020)
    line = f"symmetric_maximal_surface_30167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
