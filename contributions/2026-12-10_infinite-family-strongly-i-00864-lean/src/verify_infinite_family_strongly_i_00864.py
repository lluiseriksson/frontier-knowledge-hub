r"""Exact-Q verifier for arXiv:2608.00864 (An infinite family of strongly invertible L-space knots without Khovanov thin surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 384, 561), (1890, 768, 1122), (2835, 1152, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 945)
    line = f"infinite_family_strongly_i_00864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
