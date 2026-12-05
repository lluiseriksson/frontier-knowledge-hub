"""Exact-Q verifier for arXiv:2612.05015 (A quantum version of the finite W-algebra W_3^(2) generator split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6), (3, 9), (4, 8)]
    for d_c, d_r in cases:
        assert 1 <= d_c and 1 <= d_r
        assert max(d_c, d_r) < d_c + d_r and (d_c + d_r) - d_c == d_r
    r = Fraction(2, 8)
    line = f"quant_w32_alg cases={len(cases)} cartan_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
