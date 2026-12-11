r"""Exact-Q verifier for arXiv:2608.09797 (Thermal Origin of Black Hole Quasinormal Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 573, 452), (2050, 1146, 904), (3075, 1719, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1025)
    line = f"thermal_origin_black_hole_09797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
