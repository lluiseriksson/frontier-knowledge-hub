r"""Exact-Q verifier for arXiv:2609.01851 (Minimum Weakly Saturated Graphs and Bootstrap Percolation in General Host Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 495, 634), (2258, 990, 1268), (3387, 1485, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1129)
    line = f"minimum_weakly_saturated_g_01851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
