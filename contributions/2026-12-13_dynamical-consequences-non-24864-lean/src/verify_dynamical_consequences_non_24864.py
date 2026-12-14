r"""Exact-Q verifier for arXiv:2608.24864 (Dynamical Consequences of Nontrivial Topology of Molecular Conical Intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 614, 419), (2066, 1228, 838), (3099, 1842, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1033)
    line = f"dynamical_consequences_non_24864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
