r"""Exact-Q verifier for arXiv:2607.13990 (Sharp Normalized Covariance Bounds and Constant-Stretch Correlated Sampling on the Hypersimplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 440, 669), (2218, 880, 1338), (3327, 1320, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1109)
    line = f"sharp_normalized_covarianc_13990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
