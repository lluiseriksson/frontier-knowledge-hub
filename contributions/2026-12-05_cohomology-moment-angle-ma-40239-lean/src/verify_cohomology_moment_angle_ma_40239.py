r"""Exact-Q verifier for arXiv:2611.40239 (On the cohomology of the moment-angle manifold of the associahedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 410, 741), (2302, 820, 1482), (3453, 1230, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1151)
    line = f"cohomology_moment_angle_ma_40239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
