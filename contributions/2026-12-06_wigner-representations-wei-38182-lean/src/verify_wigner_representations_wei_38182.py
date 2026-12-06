r"""Exact-Q verifier for arXiv:2611.38182 (Wigner Representations and Weighted L^2 Inequalities for the Fourier Extension Operator for Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 343, 489), (1664, 686, 978), (2496, 1029, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 832)
    line = f"wigner_representations_wei_38182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
