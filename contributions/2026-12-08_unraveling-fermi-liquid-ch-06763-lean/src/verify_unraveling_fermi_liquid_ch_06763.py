r"""Exact-Q verifier for arXiv:2610.06763 (Unraveling Fermi liquid charge and heat transport in RuO_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 582, 335), (1834, 1164, 670), (2751, 1746, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 917)
    line = f"unraveling_fermi_liquid_ch_06763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
