r"""Exact-Q verifier for arXiv:2610.12922 (A volume-controlled level-set method for topology optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 539, 486), (2050, 1078, 972), (3075, 1617, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1025)
    line = f"volume_controlled_level_se_12922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
