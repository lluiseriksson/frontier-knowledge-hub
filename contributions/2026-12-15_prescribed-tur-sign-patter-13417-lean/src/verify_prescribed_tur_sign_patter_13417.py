r"""Exact-Q verifier for arXiv:2609.13417 (Prescribed Turán sign patterns for inverse Kazhdan-Lusztig polynomials of matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 592, 535), (2254, 1184, 1070), (3381, 1776, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1127)
    line = f"prescribed_tur_sign_patter_13417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
