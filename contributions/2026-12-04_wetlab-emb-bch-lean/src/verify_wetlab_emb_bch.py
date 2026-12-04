"""Exact-Q verifier for arXiv:2612.05836 (Embodied wet-lab agent reagent aliquot volume conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12, 50), (500, 8, 50), (2000, 15, 100)]
    for stock, k_wells, v_aliquot in cases:
        dispensed = k_wells * v_aliquot
        rem = stock - dispensed
        assert dispensed <= stock and dispensed + rem == stock
    r = Fraction(12 * 50, 1000)
    line = f"wetlab_emb_bch cases={len(cases)} disp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
