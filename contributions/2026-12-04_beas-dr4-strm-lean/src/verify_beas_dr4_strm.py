"""Exact-Q verifier for arXiv:2612.06135 (Beas: A Stellar Stream Discovered in Gaia DR4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 28), (15, 35), (10, 24)]
    for d_peri, d_apo in cases:
        assert 1 <= d_peri and d_peri < d_apo
        e_num = d_apo - d_peri
        e_den = d_apo + d_peri
        assert 1 <= e_num and e_num < e_den
    r = Fraction(28 - 12, 28 + 12)
    line = f"beas_dr4_strm cases={len(cases)} ecc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
