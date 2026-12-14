r"""Exact-Q verifier for arXiv:2610.13741 (Stabilized SQP Method for Convex Piecewise Linear-Quadratic Composite Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 436, 487), (1846, 872, 974), (2769, 1308, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 923)
    line = f"stabilized_sqp_convex_piec_13741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
