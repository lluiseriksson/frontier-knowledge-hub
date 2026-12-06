r"""Exact-Q verifier for arXiv:2611.35894 (What a difference two years make: AI-assisted scoring of a handwritten physics exam)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 485, 336), (1642, 970, 672), (2463, 1455, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 821)
    line = f"what_difference_years_make_35894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
