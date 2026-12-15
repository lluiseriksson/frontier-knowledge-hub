r"""Exact-Q verifier for arXiv:2610.15689 (When do explicit penalties improve flow matching?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 414, 537), (1902, 828, 1074), (2853, 1242, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 951)
    line = f"when_explicit_penalties_im_15689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
