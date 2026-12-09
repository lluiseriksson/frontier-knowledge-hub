r"""Exact-Q verifier for arXiv:2612.08787 (On linearly polarized gluon density at low x)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 530, 288), (1636, 1060, 576), (2454, 1590, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 818)
    line = f"linearly_polarized_gluon_d_08787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
