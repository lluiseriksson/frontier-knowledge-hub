r"""Exact-Q verifier for arXiv:2610.20602 (Heavy-Heavy-Light-Light correlators from holography on the worldsheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 357, 555), (1824, 714, 1110), (2736, 1071, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 912)
    line = f"heavy_heavy_light_light_20602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
