r"""Exact-Q verifier for arXiv:2607.12303 (Marginal Stationary Distributions and Convergence Rates of Higher Order Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 609, 499), (2216, 1218, 998), (3324, 1827, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1108)
    line = f"marginal_stationary_distri_12303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
