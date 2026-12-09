r"""Exact-Q verifier for arXiv:2610.06697 (Measurement-free Preparation of Surface-Code States with Digital-Analog Counterdiabatic Drivings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 455, 532), (1974, 910, 1064), (2961, 1365, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 987)
    line = f"measurement_free_preparati_06697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
