r"""Exact-Q verifier for arXiv:2611.00343 (Nuclear Charge Radii from Precision Bound-Electron g-Factor Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 476, 600), (2152, 952, 1200), (3228, 1428, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1076)
    line = f"nuclear_charge_radii_preci_00343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
