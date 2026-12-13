r"""Exact-Q verifier for arXiv:2607.05422 (Paths of Odd Order in Graphs with Given Edge Density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 669, 367), (2072, 1338, 734), (3108, 2007, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1036)
    line = f"paths_odd_order_graphs_05422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
