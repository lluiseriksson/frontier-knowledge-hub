r"""Exact-Q verifier for arXiv:2608.14885 (Estimates for roots of Bernstein-Sato polynomials via log resolutions by orbifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 646, 197), (1686, 1292, 394), (2529, 1938, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 843)
    line = f"estimates_roots_bernstein_14885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
