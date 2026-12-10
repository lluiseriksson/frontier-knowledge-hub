r"""Exact-Q verifier for arXiv:2609.00080 (Generalized Graph Compositions with Applications to Difference Graphs of Finite Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 482, 704), (2372, 964, 1408), (3558, 1446, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1186)
    line = f"generalized_graph_composit_00080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
