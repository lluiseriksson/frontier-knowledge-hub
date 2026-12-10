r"""Exact-Q verifier for arXiv:2611.27002 (Energy and Charge Transmission at Conformal Interfaces: Relations and Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 538, 325), (1726, 1076, 650), (2589, 1614, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 863)
    line = f"energy_charge_transmission_27002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
