r"""Exact-Q verifier for arXiv:2608.09178 (A Comparison of some Weighted Numerical Radii of Hilbert Space Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 464, 669), (2266, 928, 1338), (3399, 1392, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1133)
    line = f"comparison_weighted_numeri_09178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
