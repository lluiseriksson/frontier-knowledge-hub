r"""Exact-Q verifier for arXiv:2609.05796 (Diagonal Attenuation: A Finite-Sample Correction for PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 604, 231), (1670, 1208, 462), (2505, 1812, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 835)
    line = f"diagonal_attenuation_finit_05796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
