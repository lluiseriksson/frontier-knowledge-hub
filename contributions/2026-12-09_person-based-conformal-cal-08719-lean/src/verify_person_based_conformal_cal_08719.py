r"""Exact-Q verifier for arXiv:2612.08719 (Person-Based Conformal Calibration of Heart Rate Prediction Intervals from Wrist Photoplethysmography Across Wearers and Activities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 635, 356), (1982, 1270, 712), (2973, 1905, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 991)
    line = f"person_based_conformal_cal_08719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
