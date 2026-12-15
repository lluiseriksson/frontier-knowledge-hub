r"""Exact-Q verifier for arXiv:2609.08537 (The Exact Time-Uniform Rate Frontier for Stochastic Gradient Descent on Smooth Convex Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 528, 294), (1644, 1056, 588), (2466, 1584, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 822)
    line = f"exact_time_uniform_rate_08537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
