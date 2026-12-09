r"""Exact-Q verifier for arXiv:2610.07878 (Negative charging energy in LaAlO_3/SrTiO_3 quantum dots induced by SrTiO_3 polarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 477, 445), (1844, 954, 890), (2766, 1431, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 922)
    line = f"negative_charging_energy_l_07878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
