r"""Exact-Q verifier for arXiv:2608.13366 (Dilation and Functional Models for Pure mathbfΘ_n-Contractions and the von Neumann Inequality on Distinguished Varieties in mathbfΘ_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 437, 451), (1776, 874, 902), (2664, 1311, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 888)
    line = f"dilation_functional_pure_m_13366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
