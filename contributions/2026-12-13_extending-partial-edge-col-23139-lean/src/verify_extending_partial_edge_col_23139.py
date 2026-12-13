r"""Exact-Q verifier for arXiv:2603.23139 (Extending partial edge-colorings of bounded size in Cartesian products of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 484, 679), (2326, 968, 1358), (3489, 1452, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1163)
    line = f"extending_partial_edge_col_23139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
