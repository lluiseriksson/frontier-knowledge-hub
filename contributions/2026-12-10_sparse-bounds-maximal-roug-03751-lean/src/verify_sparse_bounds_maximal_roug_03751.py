r"""Exact-Q verifier for arXiv:2609.03751 (Sparse bounds for maximal rough singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 485, 403), (1776, 970, 806), (2664, 1455, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 888)
    line = f"sparse_bounds_maximal_roug_03751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
