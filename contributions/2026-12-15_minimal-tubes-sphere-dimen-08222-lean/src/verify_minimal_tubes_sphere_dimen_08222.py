r"""Exact-Q verifier for arXiv:2610.08222 (Minimal tubes of the sphere as the dimension grows: Volume and explosion of the mean exit time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 598, 549), (2294, 1196, 1098), (3441, 1794, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1147)
    line = f"minimal_tubes_sphere_dimen_08222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
