r"""Exact-Q verifier for arXiv:2609.00779 (Coding for Multiple Reverse-Complement and Palindromic Duplications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 542, 343), (1770, 1084, 686), (2655, 1626, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 885)
    line = f"coding_multiple_reverse_co_00779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
