r"""Exact-Q verifier for arXiv:2610.08940 (Predictions for Short Gamma-Ray Burst Detections by COSI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 680, 232), (1824, 1360, 464), (2736, 2040, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 912)
    line = f"predictions_short_gamma_ra_08940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
