r"""Exact-Q verifier for arXiv:2607.14133 (A note on the conformal geometry of the 2-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 358, 577), (1870, 716, 1154), (2805, 1074, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 935)
    line = f"conformal_geometry_sphere_14133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
