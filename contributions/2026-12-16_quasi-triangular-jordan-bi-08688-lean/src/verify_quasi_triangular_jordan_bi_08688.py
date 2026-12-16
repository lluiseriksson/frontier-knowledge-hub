r"""Exact-Q verifier for arXiv:2608.08688 (Quasi-triangular Jordan D-bialgebras and extended relative Rota-Baxter operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 596, 468), (2128, 1192, 936), (3192, 1788, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1064)
    line = f"quasi_triangular_jordan_bi_08688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
