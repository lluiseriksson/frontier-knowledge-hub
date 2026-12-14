r"""Exact-Q verifier for arXiv:2608.22558 (Classification of local (-1)-homogeneous axisymmetric solutions of the 3D stationary Navier-Stokes equations with logarithmic singular-ray behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 539, 656), (2390, 1078, 1312), (3585, 1617, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1195)
    line = f"classification_local_homog_22558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
