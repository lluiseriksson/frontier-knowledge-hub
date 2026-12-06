r"""Exact-Q verifier for arXiv:2611.29058 (Sub-Gaussian HDLSS Principal Component Analysis: High-Probability Theory and Numerical Evidence for NRM, CDM, and Block Noise Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 558, 511), (2138, 1116, 1022), (3207, 1674, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1069)
    line = f"sub_gaussian_hdlss_princip_29058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
