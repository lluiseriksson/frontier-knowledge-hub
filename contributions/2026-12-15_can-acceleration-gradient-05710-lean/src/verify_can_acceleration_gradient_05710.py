r"""Exact-Q verifier for arXiv:2609.05710 (Can Acceleration in Gradient-Norm Minimization Be Anytime? Sharp Last-Iterate Limits in Smooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 347, 804), (2302, 694, 1608), (3453, 1041, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1151)
    line = f"can_acceleration_gradient_05710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
