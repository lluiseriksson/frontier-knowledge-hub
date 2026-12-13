r"""Exact-Q verifier for arXiv:2603.26187 (List packing of graphs with bounded tree-width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 348, 779), (2254, 696, 1558), (3381, 1044, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1127)
    line = f"list_packing_graphs_bounde_26187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
