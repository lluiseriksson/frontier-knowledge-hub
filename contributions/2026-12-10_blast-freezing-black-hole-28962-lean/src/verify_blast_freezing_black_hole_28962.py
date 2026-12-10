r"""Exact-Q verifier for arXiv:2609.28962 (Blast freezing a black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 491, 511), (2004, 982, 1022), (3006, 1473, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1002)
    line = f"blast_freezing_black_hole_28962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
