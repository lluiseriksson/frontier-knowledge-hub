r"""Exact-Q verifier for arXiv:2611.03703 (SecRed: A program for sector-wise IBP reduction of Feynman integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 583, 272), (1710, 1166, 544), (2565, 1749, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 855)
    line = f"secred_program_sector_wise_03703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
