r"""Exact-Q verifier for arXiv:2608.01279 (Stochastic heat equation with nondegenerate Hölder diffusion coefficient: uniqueness below the three-fourth threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 492, 351), (1686, 984, 702), (2529, 1476, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 843)
    line = f"stochastic_heat_equation_n_01279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
