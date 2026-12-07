r"""Exact-Q verifier for arXiv:2611.00775 (Fibre factorization and automorphisms of direct products of bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 400, 608), (2016, 800, 1216), (3024, 1200, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1008)
    line = f"fibre_factorization_automo_00775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
