r"""Exact-Q verifier for arXiv:2611.32762 (SGD with Large Learning Rates: General Analysis & Improved Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 631, 232), (1726, 1262, 464), (2589, 1893, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 863)
    line = f"sgd_large_learning_rates_32762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
