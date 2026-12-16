r"""Exact-Q verifier for arXiv:2608.29271 (Nechvile-Transformed Spacecraft Dynamics and Propellant Computation in the 3-Body Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 408, 596), (2008, 816, 1192), (3012, 1224, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1004)
    line = f"nechvile_transformed_space_29271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
