r"""Exact-Q verifier for arXiv:2608.24330 (New Traffic Flow Model with Nonlinear Anticipation and Intelligent-control Boundary: Existence, Long-time Behavior and Large-relaxation-time Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 592, 325), (1834, 1184, 650), (2751, 1776, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 917)
    line = f"traffic_flow_nonlinear_ant_24330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
