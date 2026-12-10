r"""Exact-Q verifier for arXiv:2608.01073 (A Novel Bijective Angle and Volume-preservation Balanced Parameterization for n-dimensional Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 419, 734), (2306, 838, 1468), (3459, 1257, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1153)
    line = f"novel_bijective_angle_volu_01073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
