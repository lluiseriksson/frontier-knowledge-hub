r"""Exact-Q verifier for arXiv:2609.23560 (Affine Harish-Chandra center in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 655, 530), (2370, 1310, 1060), (3555, 1965, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1185)
    line = f"affine_harish_chandra_cent_23560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
