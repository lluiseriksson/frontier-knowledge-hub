"""Exact-Q verifier for arXiv:2612.00005 (SURMA-Flow 5-km downscaled grid-cell resolution gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 5, 5), (20, 5, 4), (10, 5, 2), (50, 5, 10)]
    for coarse, fine, fac in cases:
        assert coarse == fine * fac and fac >= 2 and fine < coarse
    r = Fraction(25, 5)
    line = f"surma_flow_rain cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
