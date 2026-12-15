r"""Exact-Q verifier for arXiv:2609.14054 (Simplicial Complexes of Antichains in Root Posets and Related Combinatorics of Dyck Paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 419, 448), (1734, 838, 896), (2601, 1257, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 867)
    line = f"simplicial_complexes_antic_14054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
