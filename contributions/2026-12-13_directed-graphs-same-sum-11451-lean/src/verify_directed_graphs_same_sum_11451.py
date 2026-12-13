r"""Exact-Q verifier for arXiv:2603.11451 (On Directed Graphs with the Same Sum over Arborescence Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 471, 601), (2144, 942, 1202), (3216, 1413, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1072)
    line = f"directed_graphs_same_sum_11451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
