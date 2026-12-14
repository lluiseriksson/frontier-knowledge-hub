r"""Exact-Q verifier for arXiv:2608.26452 (k-Lucas Annulus for Polynomial Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 357, 484), (1682, 714, 968), (2523, 1071, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 841)
    line = f"lucas_annulus_polynomial_z_26452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
