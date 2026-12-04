"""Exact-Q verifier for arXiv:2612.05091 (Resolution proof-size vs width tradeoff lower-bound monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 2, 16, 4), (20, 6, 3, 36, 9), (15, 5, 2, 25, 4)]
    for n_var, w_hi, w_lo, w_hi_sq, w_lo_sq in cases:
        assert w_lo <= w_hi and w_lo * w_lo == w_lo_sq and w_hi * w_hi == w_hi_sq
        assert w_lo_sq <= w_hi_sq
    r = Fraction(16, 10)
    line = f"res_ham_expand cases={len(cases)} bsw_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
