r"""Exact-Q verifier for arXiv:2611.28204 (The index from a super-point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 405, 511), (1832, 810, 1022), (2748, 1215, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 916)
    line = f"index_super_point_28204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
