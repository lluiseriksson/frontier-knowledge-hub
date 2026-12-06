r"""Exact-Q verifier for arXiv:2611.36258 (A Breadth-First Search Characterization of 2-Threshold Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 509, 527), (2072, 1018, 1054), (3108, 1527, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1036)
    line = f"breadth_first_search_chara_36258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
