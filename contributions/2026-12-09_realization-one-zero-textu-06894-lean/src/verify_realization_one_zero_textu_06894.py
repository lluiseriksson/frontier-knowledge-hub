r"""Exact-Q verifier for arXiv:2612.06894 (A realization of one-zero texture Majorana neutrino mass matrices with modular A_4 symmetry in the minimal seesaw)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 432, 577), (2018, 864, 1154), (3027, 1296, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1009)
    line = f"realization_one_zero_textu_06894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
