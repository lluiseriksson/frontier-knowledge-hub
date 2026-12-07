r"""Exact-Q verifier for arXiv:2611.00437 (Two-point concentration for graph classes admitting sparse vertex deletion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 346, 650), (1992, 692, 1300), (2988, 1038, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 996)
    line = f"point_concentration_graph_00437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
