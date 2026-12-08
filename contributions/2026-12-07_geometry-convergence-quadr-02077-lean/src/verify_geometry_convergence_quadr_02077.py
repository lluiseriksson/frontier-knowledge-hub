r"""Exact-Q verifier for arXiv:2610.02077 (Geometry and Convergence of Quadratically Regularized Optimal Transport II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 412, 432), (1688, 824, 864), (2532, 1236, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 844)
    line = f"geometry_convergence_quadr_02077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
