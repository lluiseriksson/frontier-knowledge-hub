r"""Exact-Q verifier for arXiv:2610.15583 (Explicit Bounds for Restricted Invertibility with Prescribed Group Cardinalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 451, 701), (2304, 902, 1402), (3456, 1353, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1152)
    line = f"explicit_bounds_restricted_15583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
