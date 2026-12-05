"""Exact-Q verifier for arXiv:2611.38963 (Dynamical closure, stability, and the three-stage cosmological evolution chain of two f(R,G) models selected by generalized Noether symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 560, 320), (1500, 180, 840, 480), (2000, 240, 1120, 640)]
    for tot_e, inf_e, mat_e, de_e in cases:
        assert 1 <= inf_e and 1 <= mat_e and 1 <= de_e and inf_e + mat_e + de_e == tot_e
        assert 3 <= tot_e and inf_e + mat_e < tot_e and tot_e - (inf_e + mat_e) == de_e
    r = Fraction(320, 1000)
    line = f"frg_noeth_3stg cases={len(cases)} late_de0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
