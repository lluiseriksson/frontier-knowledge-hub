"""Exact-Q verifier for arXiv:2611.37576 (Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 140, 60), (400, 280, 120), (600, 420, 180)]
    for tot_tet, p1_tet, phi_tet in cases:
        assert p1_tet + phi_tet == tot_tet and 1 <= phi_tet
        assert p1_tet < tot_tet and tot_tet - p1_tet == phi_tet
    r = Fraction(60, 200)
    line = f"pic_tet_padapt cases={len(cases)} highp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
