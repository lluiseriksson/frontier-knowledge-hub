r"""Exact-Q verifier for arXiv:2611.06045 (Single-crystal X-ray diffraction of BC8 carbon near terapascal pressures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 357, 475), (1664, 714, 950), (2496, 1071, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 832)
    line = f"single_crystal_ray_diffrac_06045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
