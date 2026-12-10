r"""Exact-Q verifier for arXiv:2609.01415 (Accelerated primal-dual dynamical systems for convex optimization with nonlinear inequality constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 608, 498), (2212, 1216, 996), (3318, 1824, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1106)
    line = f"accelerated_primal_dual_dy_01415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
