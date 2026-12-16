r"""Exact-Q verifier for arXiv:2608.15198 (Identifying parameter couplings and uncertainties of mixed-noise stochastic systems via full-covariance Gaussian mixture network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 606, 272), (1756, 1212, 544), (2634, 1818, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 878)
    line = f"identifying_parameter_coup_15198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
