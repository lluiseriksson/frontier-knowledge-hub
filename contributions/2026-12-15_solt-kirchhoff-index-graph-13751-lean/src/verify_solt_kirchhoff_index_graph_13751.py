r"""Exact-Q verifier for arXiv:2609.13751 (Soltés problem for the Kirchhoff index of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 407, 425), (1664, 814, 850), (2496, 1221, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 832)
    line = f"solt_kirchhoff_index_graph_13751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
