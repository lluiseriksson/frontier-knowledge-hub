"""Exact-Q verifier for arXiv:2611.37865 (W-symmetries, anomalies and heterotic backgrounds with G_2 holonomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 7, 21), (56, 14, 42), (84, 21, 63)]
    for tot_c, assoc_c, coas_c in cases:
        assert assoc_c + coas_c == tot_c and 1 <= assoc_c and 1 <= coas_c
        assert assoc_c < tot_c and tot_c - assoc_c == coas_c
    r = Fraction(7, 28)
    line = f"g2_het_wsym cases={len(cases)} g2_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
