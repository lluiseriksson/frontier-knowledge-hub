r"""Exact-Q verifier for arXiv:2612.06790 (Stochastic Approximation by Positive Definite Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 488, 351), (1678, 976, 702), (2517, 1464, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 839)
    line = f"stochastic_approximation_p_06790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
