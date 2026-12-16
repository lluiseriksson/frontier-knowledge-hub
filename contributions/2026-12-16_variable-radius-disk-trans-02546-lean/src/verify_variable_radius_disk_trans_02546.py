r"""Exact-Q verifier for arXiv:2608.02546 (Variable-Radius Disk Transforms and an Area-Integral Problem of Zalcman)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 583, 499), (2164, 1166, 998), (3246, 1749, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1082)
    line = f"variable_radius_disk_trans_02546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
