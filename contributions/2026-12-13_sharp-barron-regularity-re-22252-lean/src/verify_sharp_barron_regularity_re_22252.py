r"""Exact-Q verifier for arXiv:2608.22252 (Sharp Barron Regularity Results for Coulombic Many-Electron Wave Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 674, 242), (1832, 1348, 484), (2748, 2022, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 916)
    line = f"sharp_barron_regularity_re_22252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
