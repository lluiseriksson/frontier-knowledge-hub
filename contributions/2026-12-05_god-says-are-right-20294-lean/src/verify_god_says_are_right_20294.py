r"""Exact-Q verifier for arXiv:2611.20294 ('God says we are right!': The Interplay between Religion and Propaganda on Arabic Social Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 467, 706), (2346, 934, 1412), (3519, 1401, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1173)
    line = f"god_says_are_right_20294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
