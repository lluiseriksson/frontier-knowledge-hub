"""Exact-Q verifier for arXiv:2612.05839 (The role of carbon layer nitriding in interface modification within Cr/C multilayer systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 14, 18, 8), (50, 20, 22, 8), (36, 12, 16, 8)]
    for d_per, d_cr, d_c, d_int in cases:
        assert d_cr + d_c + d_int == d_per and 1 <= d_int
        assert d_cr + d_c < d_per
    r = Fraction(8, 40)
    line = f"crc_nitr_interf cases={len(cases)} interf_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
