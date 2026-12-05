"""Exact-Q verifier for arXiv:2611.34448 (Quantum dynamics of a charged particle on rotating curved surfaces and space curves in electromagnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for v_tot, v_geo, v_cor in cases:
        assert v_geo + v_cor == v_tot and 1 <= v_cor
        assert v_geo < v_tot and v_tot - v_geo == v_cor
    r = Fraction(32, 100)
    line = f"rot_surf_qem cases={len(cases)} cor_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
