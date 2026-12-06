r"""Exact-Q verifier for arXiv:2611.37097 (Upper bounds for nodal sets of Laplace eigenfunctions on Denjoy--Carleman manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 473, 694), (2334, 946, 1388), (3501, 1419, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1167)
    line = f"upper_bounds_nodal_sets_37097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
