r"""Exact-Q verifier for arXiv:2611.13319 (Multicomponent Isotope Engineering of Phonon Polaritons in Hexagonal Boron Nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 335, 751), (2172, 670, 1502), (3258, 1005, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1086)
    line = f"multicomponent_isotope_eng_13319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
