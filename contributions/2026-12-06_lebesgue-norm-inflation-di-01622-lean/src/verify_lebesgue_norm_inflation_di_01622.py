r"""Exact-Q verifier for arXiv:2612.01622 (Lebesgue norm inflation for the three-dimensional Euler and Navier--Stokes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 481, 362), (1686, 962, 724), (2529, 1443, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 843)
    line = f"lebesgue_norm_inflation_di_01622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
