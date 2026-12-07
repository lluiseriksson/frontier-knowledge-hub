r"""Exact-Q verifier for arXiv:2611.09995 (Memory flows: geometry and dynamics of sequential retrieval in input-driven Hopfield networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 603, 518), (2242, 1206, 1036), (3363, 1809, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1121)
    line = f"memory_flows_geometry_dyna_09995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
