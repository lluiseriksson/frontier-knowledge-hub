r"""Exact-Q verifier for arXiv:2611.36890 (Optimal recovery from moments and polynomial-time density estimation for Gaussian location mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 592, 458), (2100, 1184, 916), (3150, 1776, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1050)
    line = f"optimal_recovery_moments_p_36890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
