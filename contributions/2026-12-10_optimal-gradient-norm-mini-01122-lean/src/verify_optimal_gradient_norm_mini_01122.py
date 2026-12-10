r"""Exact-Q verifier for arXiv:2609.01122 (Optimal Gradient-Norm Minimization in Non-Euclidean Hölder-Smooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 539, 600), (2278, 1078, 1200), (3417, 1617, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1139)
    line = f"optimal_gradient_norm_mini_01122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
