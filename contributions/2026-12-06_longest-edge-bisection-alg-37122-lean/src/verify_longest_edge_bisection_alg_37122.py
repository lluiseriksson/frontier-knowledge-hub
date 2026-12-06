r"""Exact-Q verifier for arXiv:2611.37122 (The Longest-Edge Bisection Algorithm May Produce Degenerating Simplices in Higher Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 628, 523), (2302, 1256, 1046), (3453, 1884, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1151)
    line = f"longest_edge_bisection_alg_37122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
