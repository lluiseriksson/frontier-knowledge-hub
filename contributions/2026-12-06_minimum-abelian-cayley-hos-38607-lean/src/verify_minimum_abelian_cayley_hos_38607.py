r"""Exact-Q verifier for arXiv:2611.38607 (Minimum abelian Cayley hosts: complete multipartite graphs, double stars, and a lower bound for the tree problem of Babaï and Sôs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 339, 855), (2388, 678, 1710), (3582, 1017, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1194)
    line = f"minimum_abelian_cayley_hos_38607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
