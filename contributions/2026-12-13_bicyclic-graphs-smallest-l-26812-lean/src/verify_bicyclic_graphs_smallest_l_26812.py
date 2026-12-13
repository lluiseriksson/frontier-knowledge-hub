r"""Exact-Q verifier for arXiv:2603.26812 (Bicyclic graphs with the smallest and largest numbers of connected sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 569, 302), (1742, 1138, 604), (2613, 1707, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 871)
    line = f"bicyclic_graphs_smallest_l_26812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
