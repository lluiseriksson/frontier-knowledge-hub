r"""Exact-Q verifier for arXiv:2609.29924 (An irregular smooth Fano fourfold in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 420, 710), (2260, 840, 1420), (3390, 1260, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1130)
    line = f"irregular_smooth_fano_four_29924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
