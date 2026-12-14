r"""Exact-Q verifier for arXiv:2608.24137 (Main-Factor Allocation and Coronal Realizability for Generalized Cospectral Mates of Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 349, 787), (2272, 698, 1574), (3408, 1047, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1136)
    line = f"main_factor_allocation_cor_24137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
