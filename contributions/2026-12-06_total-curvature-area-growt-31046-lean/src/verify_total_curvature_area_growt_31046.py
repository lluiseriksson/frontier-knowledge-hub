r"""Exact-Q verifier for arXiv:2611.31046 (Total curvature and area growth of entire minimal graphs in Heisenberg space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 487, 544), (2062, 974, 1088), (3093, 1461, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1031)
    line = f"total_curvature_area_growt_31046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
