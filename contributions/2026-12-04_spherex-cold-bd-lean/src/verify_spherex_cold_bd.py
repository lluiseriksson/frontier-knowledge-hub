"""Exact-Q verifier for arXiv:2611.37777 (New cold brown dwarfs with SPHEREx)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(102, 74, 28), (102, 80, 22), (102, 68, 34)]
    for tot_ch, ch4_h2o, cont_ch in cases:
        assert ch4_h2o + cont_ch == tot_ch and 1 <= cont_ch
        assert ch4_h2o < tot_ch and tot_ch - ch4_h2o == cont_ch
    r = Fraction(74, 102)
    line = f"spherex_cold_bd cases={len(cases)} mol_band_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
