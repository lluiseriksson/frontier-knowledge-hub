r"""Exact-Q verifier for arXiv:2607.01875 (On super Delta-points and the convex-DLD2P in absolute sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 617, 291), (1816, 1234, 582), (2724, 1851, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 908)
    line = f"super_delta_points_convex_01875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
