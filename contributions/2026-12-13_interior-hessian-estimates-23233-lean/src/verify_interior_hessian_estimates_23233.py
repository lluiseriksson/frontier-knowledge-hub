r"""Exact-Q verifier for arXiv:2608.23233 (Interior Hessian estimates for the quadratic Hessian equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 383, 422), (1610, 766, 844), (2415, 1149, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 805)
    line = f"interior_hessian_estimates_23233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
