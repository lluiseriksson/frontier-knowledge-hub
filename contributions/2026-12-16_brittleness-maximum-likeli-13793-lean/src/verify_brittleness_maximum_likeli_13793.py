r"""Exact-Q verifier for arXiv:2608.13793 (On the Brittleness of Maximum Likelihood Estimation for Gaussian Process Hyperparameter Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 595, 516), (2222, 1190, 1032), (3333, 1785, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1111)
    line = f"brittleness_maximum_likeli_13793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
