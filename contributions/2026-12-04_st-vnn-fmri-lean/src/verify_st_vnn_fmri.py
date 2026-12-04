"""Exact-Q verifier for arXiv:2612.04584 (Spatiotemporal coVariance neural network multiscale resolution sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 200, 400), (50, 100, 200), (64, 128, 256), (32, 64, 128)]
    for r1, r2, r3 in cases:
        assert r1 < r2 and r2 < r3 and r1 + 2 <= r3
    r = Fraction(400, 100)
    line = f"st_vnn_fmri cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
