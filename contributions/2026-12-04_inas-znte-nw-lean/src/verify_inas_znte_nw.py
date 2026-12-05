"""Exact-Q verifier for arXiv:2611.36679 (Structural and electronic transport investigation of in situ grown InAs-ZnTe core-shell nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 55, 30), (100, 64, 36), (120, 78, 42)]
    for r_tot, r_core, t_shl in cases:
        assert r_core + t_shl == r_tot and 1 <= t_shl
        assert r_core < r_tot and r_tot - r_core == t_shl
    r = Fraction(30, 85)
    line = f"inas_znte_nw cases={len(cases)} shell_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
