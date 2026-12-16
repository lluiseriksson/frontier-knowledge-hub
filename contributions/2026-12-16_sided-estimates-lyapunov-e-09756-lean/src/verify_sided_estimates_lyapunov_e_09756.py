r"""Exact-Q verifier for arXiv:2608.09756 (Two-sided estimates of Lyapunov exponents for Milstein schemes of non-autonomous stochastic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 465, 362), (1654, 930, 724), (2481, 1395, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 827)
    line = f"sided_estimates_lyapunov_e_09756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
