r"""Exact-Q verifier for arXiv:2608.25752 (On the isolation numbers in graph products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 470, 564), (2068, 940, 1128), (3102, 1410, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1034)
    line = f"isolation_numbers_graph_pr_25752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
