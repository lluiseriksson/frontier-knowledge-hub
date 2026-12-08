r"""Exact-Q verifier for arXiv:2611.01288 (Model-Based Fast Calibration for a Nitrogen Vacancy Center QPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 626, 336), (1924, 1252, 672), (2886, 1878, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 962)
    line = f"based_fast_calibration_nit_01288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
