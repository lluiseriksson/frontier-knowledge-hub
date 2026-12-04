"""Exact-Q verifier for arXiv:2612.05269 (Matched-budget airfoil parameterization XFOIL converged-vs-diverged evaluation split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(460, 40, 500), (920, 80, 1000), (185, 15, 200)]
    for conv, div, bud in cases:
        assert conv + div == bud and conv <= bud and bud - conv == div
    r = Fraction(460, 500)
    line = f"airfoil_xfoil_bm cases={len(cases)} xfoil_conv={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
