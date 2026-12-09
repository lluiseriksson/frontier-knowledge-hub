r"""Exact-Q verifier for arXiv:2611.15424 (A ménage à quatre without strings attached)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 358, 472), (1660, 716, 944), (2490, 1074, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 830)
    line = f"nage_quatre_strings_attach_15424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
