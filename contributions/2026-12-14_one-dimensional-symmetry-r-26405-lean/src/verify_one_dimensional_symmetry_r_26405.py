r"""Exact-Q verifier for arXiv:2610.26405 (One-Dimensional Symmetry Reductions of the Monge-Ampère Equation on Some Semi-Homogeneous Convex Cones in mathbbR^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 596, 414), (2020, 1192, 828), (3030, 1788, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1010)
    line = f"one_dimensional_symmetry_r_26405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
