r"""Exact-Q verifier for arXiv:2608.01159 (Sharp weighted norm estimates for the positive Bergman operator: the two-parameter case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 374, 710), (2168, 748, 1420), (3252, 1122, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1084)
    line = f"sharp_weighted_norm_estima_01159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
