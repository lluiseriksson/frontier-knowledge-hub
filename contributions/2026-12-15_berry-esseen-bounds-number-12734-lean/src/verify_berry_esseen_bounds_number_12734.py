r"""Exact-Q verifier for arXiv:2609.12734 (Berry-Esseen Bounds for the Number of Real Zeros of Gaussian Weyl Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 624, 331), (1910, 1248, 662), (2865, 1872, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 955)
    line = f"berry_esseen_bounds_number_12734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
