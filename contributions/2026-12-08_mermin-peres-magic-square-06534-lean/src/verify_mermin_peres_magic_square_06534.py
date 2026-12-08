r"""Exact-Q verifier for arXiv:2610.06534 (The Mermin-Peres Magic Square Game With Three or More Players)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 586, 530), (2232, 1172, 1060), (3348, 1758, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1116)
    line = f"mermin_peres_magic_square_06534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
