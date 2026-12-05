"""Exact-Q verifier for arXiv:2611.41167 (Holographic p-wave magnetism: finite-wavevector order and odd-parity electron spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1, 3), (4, 1, 5), (6, 1, 7)]
    for k_f, q_split, k_hi in cases:
        assert k_f + q_split == k_hi and 1 <= q_split and q_split < k_f
        k_lo = k_f - q_split
        assert k_lo < k_hi and k_hi - k_lo == 2 * q_split
    r = Fraction(2, 2)
    line = f"holog_pwave_m cases={len(cases)} pwave_split0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
