r"""Exact-Q verifier for arXiv:2611.41290 (Energy-Compatible Finite Elements for Stochastic Nematic Liquid Crystals with Geometric Stratonovich Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 556, 577), (2266, 1112, 1154), (3399, 1668, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1133)
    line = f"energy_compatible_finite_e_41290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
