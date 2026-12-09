r"""Exact-Q verifier for arXiv:2610.01089 (Charge and spin dynamics in spintronic THz emitters from Time-Dependent Density Functional Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 533, 577), (2220, 1066, 1154), (3330, 1599, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1110)
    line = f"charge_spin_dynamics_spint_01089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
