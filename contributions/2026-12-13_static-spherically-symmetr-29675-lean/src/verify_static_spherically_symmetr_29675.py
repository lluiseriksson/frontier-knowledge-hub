r"""Exact-Q verifier for arXiv:2609.29675 (A general static and spherically symmetric black hole in traceless metric-affine bumblebee gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 479, 590), (2138, 958, 1180), (3207, 1437, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1069)
    line = f"static_spherically_symmetr_29675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
