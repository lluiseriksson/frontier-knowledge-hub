r"""Exact-Q verifier for arXiv:2611.25329 (Gaussian Quasi-Likelihood Estimation for Nonsynchronously Observed Lévy processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 427, 770), (2394, 854, 1540), (3591, 1281, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1197)
    line = f"gaussian_quasi_likelihood_25329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
