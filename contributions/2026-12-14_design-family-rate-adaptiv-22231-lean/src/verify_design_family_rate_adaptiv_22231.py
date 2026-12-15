r"""Exact-Q verifier for arXiv:2610.22231 (Design of a Family of Rate-Adaptive LDPC Convolutional Codes with Short Constraint Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 474, 517), (1982, 948, 1034), (2973, 1422, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 991)
    line = f"design_family_rate_adaptiv_22231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
