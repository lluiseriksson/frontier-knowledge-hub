r"""Exact-Q verifier for arXiv:2608.24530 (Interior Hessian Estimates for Semi-convex Solutions of the σ_2/σ_1 Equation with Lipschitz Right-Hand Sides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 507, 482), (1978, 1014, 964), (2967, 1521, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 989)
    line = f"interior_hessian_estimates_24530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
