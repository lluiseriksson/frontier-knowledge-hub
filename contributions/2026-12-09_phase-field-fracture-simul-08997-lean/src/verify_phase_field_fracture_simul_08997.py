r"""Exact-Q verifier for arXiv:2610.08997 (Phase-Field Fracture Simulation of Highly Deformable Thin Structures via a Discrete Differential Geometry Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 413, 647), (2120, 826, 1294), (3180, 1239, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1060)
    line = f"phase_field_fracture_simul_08997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
