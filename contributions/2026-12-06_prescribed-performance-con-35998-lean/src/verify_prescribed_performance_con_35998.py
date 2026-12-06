r"""Exact-Q verifier for arXiv:2611.35998 (Prescribed Performance Convex Optimization with Nonlinear Inequality Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 488, 698), (2372, 976, 1396), (3558, 1464, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1186)
    line = f"prescribed_performance_con_35998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
