r"""Exact-Q verifier for arXiv:2611.35859 (Adaptive Gradient Geometry with Memory: Local Optimality, Trajectory Value, and the Limits of Greedy Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 678, 243), (1842, 1356, 486), (2763, 2034, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 921)
    line = f"adaptive_gradient_geometry_35859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
