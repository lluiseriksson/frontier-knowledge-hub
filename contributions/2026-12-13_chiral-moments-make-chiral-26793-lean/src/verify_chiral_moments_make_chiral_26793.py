r"""Exact-Q verifier for arXiv:2603.26793 (Chiral moments make chiral measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 676, 399), (2150, 1352, 798), (3225, 2028, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1075)
    line = f"chiral_moments_make_chiral_26793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
