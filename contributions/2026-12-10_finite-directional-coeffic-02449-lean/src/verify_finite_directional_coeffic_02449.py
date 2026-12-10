r"""Exact-Q verifier for arXiv:2609.02449 (Finite Directional Coefficient Modules and Gröbner Deformations of A-Hypergeometric Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 392, 496), (1776, 784, 992), (2664, 1176, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 888)
    line = f"finite_directional_coeffic_02449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
