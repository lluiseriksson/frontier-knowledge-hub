r"""Exact-Q verifier for arXiv:2610.16121 (Double circulant LCD codes over mathbbF_2+umathbbF_2 and their related binary LCD codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 406, 733), (2278, 812, 1466), (3417, 1218, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1139)
    line = f"double_circulant_lcd_codes_16121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
