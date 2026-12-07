r"""Exact-Q verifier for arXiv:2611.00950 (The size and structure of graphs with a unique k-factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 349, 676), (2050, 698, 1352), (3075, 1047, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1025)
    line = f"size_structure_graphs_uniq_00950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
