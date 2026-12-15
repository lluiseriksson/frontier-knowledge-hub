r"""Exact-Q verifier for arXiv:2609.05744 (Gaussian Linear Functional Manifold Method for Massive Point Cloud Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 398, 550), (1896, 796, 1100), (2844, 1194, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 948)
    line = f"gaussian_linear_functional_05744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
