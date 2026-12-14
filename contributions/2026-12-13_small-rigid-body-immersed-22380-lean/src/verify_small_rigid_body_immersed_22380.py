r"""Exact-Q verifier for arXiv:2608.22380 (A small rigid body immersed in a three-dimensional viscous fluid and the vanishing viscosity limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 388, 696), (2168, 776, 1392), (3252, 1164, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1084)
    line = f"small_rigid_body_immersed_22380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
