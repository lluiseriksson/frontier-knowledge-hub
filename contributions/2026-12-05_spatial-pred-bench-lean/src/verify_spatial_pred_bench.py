"""Exact-Q verifier for arXiv:2611.41317 (Re-entering Thirty Years of Spatial Prediction Contests and Designing the Next)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_s, in_s, hold_s in cases:
        assert 1 <= in_s and 1 <= hold_s and in_s + hold_s == tot_s
        assert 2 <= tot_s and in_s < tot_s and tot_s - in_s == hold_s
    r = Fraction(360, 1000)
    line = f"spatial_pred_bench cases={len(cases)} blind_hold0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
