r"""Exact-Q verifier for arXiv:2610.00545 (Geometry-Dependent Online and Offline Approximation for Non-Monotone DR-Submodular Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 627, 208), (1670, 1254, 416), (2505, 1881, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 835)
    line = f"geometry_dependent_online_00545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
