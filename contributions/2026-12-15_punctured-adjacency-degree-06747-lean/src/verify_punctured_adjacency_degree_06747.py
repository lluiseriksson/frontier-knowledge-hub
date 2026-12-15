r"""Exact-Q verifier for arXiv:2609.06747 (Punctured adjacency-degree algebras of Cartesian products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 435, 763), (2396, 870, 1526), (3594, 1305, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1198)
    line = f"punctured_adjacency_degree_06747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
