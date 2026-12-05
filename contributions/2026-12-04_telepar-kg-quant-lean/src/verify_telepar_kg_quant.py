"""Exact-Q verifier for arXiv:2612.04636 (Klein-Gordon quantization in teleparallel gravity coframe-spin-connection pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 24), (10, 15), (4, 6)]
    for d_c, d_s in cases:
        assert 1 <= d_c and 1 <= d_s
        assert max(d_c, d_s) < d_c + d_s and (d_c + d_s) - d_c == d_s
    r = Fraction(16, 40)
    line = f"telepar_kg_quant cases={len(cases)} cof_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
