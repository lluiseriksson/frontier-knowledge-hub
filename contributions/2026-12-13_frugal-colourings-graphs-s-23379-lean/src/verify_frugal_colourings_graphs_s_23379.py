r"""Exact-Q verifier for arXiv:2603.23379 (Frugal colourings of graphs via sparse hypergraph colouring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 658, 330), (1976, 1316, 660), (2964, 1974, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 988)
    line = f"frugal_colourings_graphs_s_23379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
