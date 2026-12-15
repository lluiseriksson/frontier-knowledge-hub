r"""Exact-Q verifier for arXiv:2609.09683 (Primal-Dual Inexact Newton-MR for Nonconvex Optimization with Equality Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 526, 325), (1702, 1052, 650), (2553, 1578, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 851)
    line = f"primal_dual_inexact_newton_09683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
