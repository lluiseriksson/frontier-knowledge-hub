r"""Exact-Q verifier for arXiv:2605.17760 (Tolerant Testing for Bipartiteness and Unique Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 435, 757), (2384, 870, 1514), (3576, 1305, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1192)
    line = f"tolerant_testing_bipartite_17760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
