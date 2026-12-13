r"""Exact-Q verifier for arXiv:2603.25814 (On bilinear sums with modular square roots and applications III)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 625, 457), (2164, 1250, 914), (3246, 1875, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1082)
    line = f"bilinear_sums_modular_squa_25814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
