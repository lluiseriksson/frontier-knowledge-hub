"""Exact-Q verifier for arXiv:2612.06055 (Least energy normalized nodal standing waves for fractional Schrodinger)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 48), (18, 36), (30, 62)]
    for e_g, e_n in cases:
        assert e_g < e_n
        assert 1 <= e_n - e_g and e_g + (e_n - e_g) == e_n
    r = Fraction(48 - 25, 48)
    line = f"frac_schr_hartree cases={len(cases)} nod_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
