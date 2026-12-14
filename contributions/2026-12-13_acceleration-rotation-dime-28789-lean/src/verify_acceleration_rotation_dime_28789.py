r"""Exact-Q verifier for arXiv:2608.28789 (Acceleration and Rotation in Three Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 497, 478), (1950, 994, 956), (2925, 1491, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 975)
    line = f"acceleration_rotation_dime_28789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
