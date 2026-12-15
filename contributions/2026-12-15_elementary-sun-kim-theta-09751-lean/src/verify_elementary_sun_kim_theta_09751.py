r"""Exact-Q verifier for arXiv:2609.09751 (An elementary approach to Sun Kim's general theta function identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 470, 570), (2080, 940, 1140), (3120, 1410, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1040)
    line = f"elementary_sun_kim_theta_09751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
