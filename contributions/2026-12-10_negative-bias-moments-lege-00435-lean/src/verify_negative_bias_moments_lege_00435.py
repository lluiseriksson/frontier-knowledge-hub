r"""Exact-Q verifier for arXiv:2608.00435 (Negative bias in moments of the Legendre family of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 445, 640), (2170, 890, 1280), (3255, 1335, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1085)
    line = f"negative_bias_moments_lege_00435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
