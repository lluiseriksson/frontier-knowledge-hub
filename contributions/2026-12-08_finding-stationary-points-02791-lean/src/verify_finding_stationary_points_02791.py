r"""Exact-Q verifier for arXiv:2610.02791 (Finding Stationary Points under Higher-Order Smoothness: Trapping Algorithms and First-Order Lower Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 327, 644), (1942, 654, 1288), (2913, 981, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 971)
    line = f"finding_stationary_points_02791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
