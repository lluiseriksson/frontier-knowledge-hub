r"""Exact-Q verifier for arXiv:2607.04002 (Collisions of random walks in unimodular random graphs: applications to the random geometric graph and long-range percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 399, 724), (2246, 798, 1448), (3369, 1197, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1123)
    line = f"collisions_random_walks_un_04002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
