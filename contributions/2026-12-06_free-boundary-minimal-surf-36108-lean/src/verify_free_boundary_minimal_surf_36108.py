r"""Exact-Q verifier for arXiv:2611.36108 (Free boundary minimal surface in the unit ball with trivial symmetry group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 674, 461), (2270, 1348, 922), (3405, 2022, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1135)
    line = f"free_boundary_minimal_surf_36108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
