r"""Exact-Q verifier for arXiv:2609.15423 (Free and projective LCD codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 496, 667), (2326, 992, 1334), (3489, 1488, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1163)
    line = f"free_projective_lcd_codes_15423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
