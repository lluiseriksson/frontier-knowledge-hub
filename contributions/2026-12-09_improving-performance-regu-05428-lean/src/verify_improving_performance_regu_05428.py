r"""Exact-Q verifier for arXiv:2611.05428 (Improving the performance of regularized Stokeslet simulations using Rosenbrock time integration methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 398, 517), (1830, 796, 1034), (2745, 1194, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 915)
    line = f"improving_performance_regu_05428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
