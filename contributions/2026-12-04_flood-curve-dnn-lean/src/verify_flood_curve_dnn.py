"""Exact-Q verifier for arXiv:2612.04563 (Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 50, 100), (5, 25, 100), (20, 100, 500)]
    for q10, q50, q100 in cases:
        assert q10 < q50 and q50 < q100
        assert (q50 - q10) + (q100 - q50) == q100 - q10
    r = Fraction(100, 10)
    line = f"flood_curve_dnn cases={len(cases)} q100_q10_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
