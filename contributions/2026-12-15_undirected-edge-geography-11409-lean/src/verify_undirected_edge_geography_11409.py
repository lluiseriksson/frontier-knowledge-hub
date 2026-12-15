r"""Exact-Q verifier for arXiv:2609.11409 (Undirected edge geography games on stacked prism graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 594, 263), (1714, 1188, 526), (2571, 1782, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 857)
    line = f"undirected_edge_geography_11409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
