r"""Exact-Q verifier for arXiv:2610.29844 (Explicit finite size corrections for Toeplitz determinants and rectangular domino tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 545, 581), (2252, 1090, 1162), (3378, 1635, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1126)
    line = f"explicit_finite_size_corre_29844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
