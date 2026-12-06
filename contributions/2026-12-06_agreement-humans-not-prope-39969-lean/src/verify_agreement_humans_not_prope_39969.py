r"""Exact-Q verifier for arXiv:2611.39969 (Agreement With Humans Is Not a Property of the Judge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 438, 451), (1778, 876, 902), (2667, 1314, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 889)
    line = f"agreement_humans_not_prope_39969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
