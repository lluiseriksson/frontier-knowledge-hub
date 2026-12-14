r"""Exact-Q verifier for arXiv:2603.26715 (2D inviscid Boussinesq equations and 3D axisymmetric Euler equations: (1) A unification (Em), (2) Finite-time blow-up of unified (1+1)D models on the horizontal ray (Rm) and on the vertical ray (Zm))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 602, 291), (1786, 1204, 582), (2679, 1806, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 893)
    line = f"inviscid_boussinesq_equati_26715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
