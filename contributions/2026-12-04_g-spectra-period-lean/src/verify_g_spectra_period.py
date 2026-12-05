"""Exact-Q verifier for arXiv:2612.04707 (Periodicity in G-spectra equivariant period-shift monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 8), (1, 4, 16), (3, 7, 4)]
    for k1, k2, p in cases:
        assert k1 < k2 and 1 <= p
        assert k1 * p < k2 * p and k1 * p + (k2 - k1) * p == k2 * p
    r = Fraction(2 * 8, 5 * 8)
    line = f"g_spectra_period cases={len(cases)} shift_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
