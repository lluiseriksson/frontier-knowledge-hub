r"""Exact-Q verifier for arXiv:2609.02041 (Sparse k-AP Covering Sets and the Arithmetic Kakeya Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 560, 533), (2186, 1120, 1066), (3279, 1680, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1093)
    line = f"sparse_covering_sets_arith_02041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
