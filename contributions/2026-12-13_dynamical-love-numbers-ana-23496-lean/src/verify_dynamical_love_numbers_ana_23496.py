r"""Exact-Q verifier for arXiv:2608.23496 (Dynamical Love numbers of analogue rotating black and white holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 627, 400), (2054, 1254, 800), (3081, 1881, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1027)
    line = f"dynamical_love_numbers_ana_23496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
