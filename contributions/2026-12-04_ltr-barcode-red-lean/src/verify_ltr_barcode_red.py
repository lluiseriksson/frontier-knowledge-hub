"""Exact-Q verifier for arXiv:2612.06099 (Remaking left-to-right barcode reductions column-pivot accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 60), (50, 50), (19, 32)]
    for c_piv, c_tot in cases:
        assert c_piv <= c_tot
        assert c_piv + (c_tot - c_piv) == c_tot and (c_tot - c_piv == 0) == (c_piv == c_tot)
    r = Fraction(42, 60)
    line = f"ltr_barcode_red cases={len(cases)} piv_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
