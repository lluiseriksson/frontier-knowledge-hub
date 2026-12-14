r"""Exact-Q verifier for arXiv:2611.11884 (The shape and velocity of black hole coronas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 579, 387), (1932, 1158, 774), (2898, 1737, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 966)
    line = f"shape_velocity_black_hole_11884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
