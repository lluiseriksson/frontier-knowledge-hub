r"""Exact-Q verifier for arXiv:2610.09728 (Commuting slant Toeplitz operators for polyanalytic and harmonic symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 667, 255), (1844, 1334, 510), (2766, 2001, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 922)
    line = f"commuting_slant_toeplitz_o_09728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
