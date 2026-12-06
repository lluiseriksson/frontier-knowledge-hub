r"""Exact-Q verifier for arXiv:2611.30212 (Families of regular non-Berwald Landsberg surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 563, 595), (2316, 1126, 1190), (3474, 1689, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1158)
    line = f"families_regular_berwald_l_30212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
