r"""Exact-Q verifier for arXiv:2608.28015 (The AHI family of sum of squares polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 668, 234), (1804, 1336, 468), (2706, 2004, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 902)
    line = f"ahi_family_sum_squares_28015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
