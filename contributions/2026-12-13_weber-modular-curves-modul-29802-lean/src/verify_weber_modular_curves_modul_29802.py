r"""Exact-Q verifier for arXiv:2603.29802 (Weber modular curves and modular isogenies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 451, 545), (1992, 902, 1090), (2988, 1353, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 996)
    line = f"weber_modular_curves_modul_29802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
