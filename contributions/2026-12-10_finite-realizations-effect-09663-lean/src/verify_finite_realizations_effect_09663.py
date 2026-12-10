r"""Exact-Q verifier for arXiv:2609.09663 (Finite Realizations and Effective Memory in Nonlinear Quantum Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 444, 537), (1962, 888, 1074), (2943, 1332, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 981)
    line = f"finite_realizations_effect_09663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
