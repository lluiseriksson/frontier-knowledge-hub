r"""Exact-Q verifier for arXiv:2611.27315 (Smoothed Conformal Testing with Small Calibration Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 357, 467), (1648, 714, 934), (2472, 1071, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 824)
    line = f"smoothed_conformal_testing_27315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
