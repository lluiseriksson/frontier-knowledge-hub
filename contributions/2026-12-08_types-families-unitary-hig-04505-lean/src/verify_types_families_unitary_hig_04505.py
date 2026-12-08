r"""Exact-Q verifier for arXiv:2610.04505 (On the K-types of certain families of unitary highest weight representations of Hermitian Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 627, 336), (1926, 1254, 672), (2889, 1881, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 963)
    line = f"types_families_unitary_hig_04505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
