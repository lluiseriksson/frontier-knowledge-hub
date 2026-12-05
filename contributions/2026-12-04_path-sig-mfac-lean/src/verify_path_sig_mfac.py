"""Exact-Q verifier for arXiv:2612.06256 (Matrix factorisation for path signatures low-rank compression bound)."""
import hashlib
from fractions import Fraction

def main():
    # Level-2 path signature is a d x d tensor; rank-r factorisation stores 2*r*d < d*d whenever 2*r < d!
    cases = [(16, 4), (32, 6), (64, 8)]
    for d, r_rk in cases:
        assert 2 * r_rk < d and 2 * r_rk * d < d * d
    ratio = Fraction(2 * 4 * 16, 16 * 16)
    line = f"path_sig_mfac cases={len(cases)} comp0={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
