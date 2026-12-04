"""Exact-Q verifier for arXiv:2612.05826 (Temporal second-order finite-difference acceleration identity for video detection)."""
import hashlib
from fractions import Fraction

def main():
    # Second-order temporal difference (x2 - x1) - (x1 - x0) == x2 + x0 - 2*x1; vanishes on constant-velocity linear motion!
    cases = [(10, 15, 20, 0), (10, 15, 28, 8), (5, 12, 14, -5)]
    for x0, x1, x2, acc in cases:
        assert (x2 - x1) - (x1 - x0) == x2 + x0 - 2 * x1 == acc
    r = Fraction(8, 28 - 10)
    line = f"temp_aivid_det cases={len(cases)} accel_norm1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
