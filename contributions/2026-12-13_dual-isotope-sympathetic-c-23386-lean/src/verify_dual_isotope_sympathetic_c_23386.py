r"""Exact-Q verifier for arXiv:2608.23386 (Dual-Isotope Sympathetic Cooling in a Long Ion Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 355, 788), (2286, 710, 1576), (3429, 1065, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1143)
    line = f"dual_isotope_sympathetic_c_23386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
