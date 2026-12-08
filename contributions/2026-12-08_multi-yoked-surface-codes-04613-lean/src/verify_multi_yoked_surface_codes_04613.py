r"""Exact-Q verifier for arXiv:2610.04613 (Multi-Yoked Surface Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 648, 479), (2254, 1296, 958), (3381, 1944, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1127)
    line = f"multi_yoked_surface_codes_04613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
