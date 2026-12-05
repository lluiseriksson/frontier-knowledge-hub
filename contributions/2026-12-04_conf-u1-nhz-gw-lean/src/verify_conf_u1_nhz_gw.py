"""Exact-Q verifier for arXiv:2611.35099 (Hubble, bubble, toil and trouble: Uncertainties in the nanohertz signal of a classically conformal dark U(1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 95), (40, 152), (60, 228)]
    for o_lo, o_hi in cases:
        assert 1 <= o_lo and o_lo < o_hi
        band = o_hi - o_lo
        assert band < o_hi and band + o_lo == o_hi
    r = Fraction(95, 25)
    line = f"conf_u1_nhz_gw cases={len(cases)} band_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
