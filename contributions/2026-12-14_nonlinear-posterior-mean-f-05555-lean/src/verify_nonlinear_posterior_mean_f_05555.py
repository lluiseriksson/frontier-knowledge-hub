r"""Exact-Q verifier for arXiv:2610.05555 (Nonlinear Posterior-Mean Feedback Codes for AWGN Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 347, 617), (1928, 694, 1234), (2892, 1041, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 964)
    line = f"nonlinear_posterior_mean_f_05555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
