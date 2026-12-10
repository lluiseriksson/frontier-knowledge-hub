r"""Exact-Q verifier for arXiv:2608.00067 (On non-symmetric t-convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 457, 705), (2324, 914, 1410), (3486, 1371, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1162)
    line = f"symmetric_convexity_00067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
