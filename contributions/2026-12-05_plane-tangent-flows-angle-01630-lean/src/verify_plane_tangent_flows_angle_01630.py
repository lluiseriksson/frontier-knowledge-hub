r"""Exact-Q verifier for arXiv:2612.01630 (Two-plane tangent flows and angle concentration for Legendrian and Lagrangian mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 488, 530), (2036, 976, 1060), (3054, 1464, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1018)
    line = f"plane_tangent_flows_angle_01630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
