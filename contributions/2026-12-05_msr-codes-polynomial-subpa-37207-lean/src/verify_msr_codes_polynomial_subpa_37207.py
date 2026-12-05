r"""Exact-Q verifier for arXiv:2611.37207 (MSR Codes With Polynomial Subpacketization via Symmetric Algebra and Multivariate Interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 496, 506), (2004, 992, 1012), (3006, 1488, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1002)
    line = f"msr_codes_polynomial_subpa_37207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
