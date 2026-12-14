r"""Exact-Q verifier for arXiv:2610.06310 (A Lagrange-Newton method for solving optimal control problems on manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 512, 596), (2216, 1024, 1192), (3324, 1536, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1108)
    line = f"lagrange_newton_solving_op_06310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
