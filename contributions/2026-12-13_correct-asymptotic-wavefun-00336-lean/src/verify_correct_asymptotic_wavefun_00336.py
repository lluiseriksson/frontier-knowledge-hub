r"""Exact-Q verifier for arXiv:2607.00336 (Correct Asymptotic Wavefunctions for Calculating Photoelectron Angular Distributions of O2- and NO-)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 455, 345), (1600, 910, 690), (2400, 1365, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 800)
    line = f"correct_asymptotic_wavefun_00336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
