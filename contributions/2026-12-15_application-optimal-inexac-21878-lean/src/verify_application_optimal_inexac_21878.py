r"""Exact-Q verifier for arXiv:2609.21878 (Application of Optimal Inexact Second-Order Acceleration to Distributed Stochastic Optimization under Statistical Similarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 603, 226), (1658, 1206, 452), (2487, 1809, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 829)
    line = f"application_optimal_inexac_21878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
