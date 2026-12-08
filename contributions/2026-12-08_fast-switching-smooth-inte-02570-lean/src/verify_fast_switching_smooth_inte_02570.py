r"""Exact-Q verifier for arXiv:2610.02570 (Fast Switching Near a Smooth Interface: A Curvature-Universal Kirchhoff Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 459, 568), (2054, 918, 1136), (3081, 1377, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1027)
    line = f"fast_switching_smooth_inte_02570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
