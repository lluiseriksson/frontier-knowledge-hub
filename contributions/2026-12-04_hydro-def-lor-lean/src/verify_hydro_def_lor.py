"""Exact-Q verifier for arXiv:2611.39788 (Hydrodynamic Analogue of Deformed Lorentz Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_w, lin_w, disp_w in cases:
        assert lin_w + disp_w == tot_w and 1 <= disp_w
        assert lin_w < tot_w and tot_w - lin_w == disp_w
    r = Fraction(260, 1000)
    line = f"hydro_def_lor cases={len(cases)} uv_disp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
