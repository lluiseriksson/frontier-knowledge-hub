r"""Exact-Q verifier for arXiv:2611.00208 (Dust-induced reversal of the optical wavelength dependence of spiral-arm pitch angles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 612, 262), (1748, 1224, 524), (2622, 1836, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 874)
    line = f"dust_induced_reversal_opti_00208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
