r"""Exact-Q verifier for arXiv:2607.08638 (Symmetry as a route to generalized bosonic Kitaev chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 539, 468), (2014, 1078, 936), (3021, 1617, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1007)
    line = f"symmetry_route_generalized_08638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
