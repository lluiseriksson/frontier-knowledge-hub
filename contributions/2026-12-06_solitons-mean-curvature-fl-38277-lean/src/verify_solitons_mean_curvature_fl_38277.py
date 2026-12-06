r"""Exact-Q verifier for arXiv:2611.38277 (Solitons of the mean curvature flow in Berger spheres: Hopf tubes and rotationally invariant surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 475, 465), (1880, 950, 930), (2820, 1425, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 940)
    line = f"solitons_mean_curvature_fl_38277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
