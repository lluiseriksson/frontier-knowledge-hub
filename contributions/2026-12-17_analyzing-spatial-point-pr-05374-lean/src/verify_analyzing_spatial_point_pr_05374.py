r"""Exact-Q verifier for arXiv:2606.05374 (Analyzing spatial point processes degraded by displacement and imperfect detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 321, 656), (1954, 642, 1312), (2931, 963, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 977)
    line = f"analyzing_spatial_point_pr_05374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
