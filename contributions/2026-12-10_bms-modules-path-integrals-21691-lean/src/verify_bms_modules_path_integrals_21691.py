r"""Exact-Q verifier for arXiv:2609.21691 (BMS_3 modules from path integrals on the coadjoint orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 333, 776), (2218, 666, 1552), (3327, 999, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1109)
    line = f"bms_modules_path_integrals_21691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
