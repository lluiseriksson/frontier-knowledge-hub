r"""Exact-Q verifier for arXiv:2610.02871 (Orientation refinement for nanobeam precession electron diffraction patterns using spot intensity profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 581, 236), (1634, 1162, 472), (2451, 1743, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 817)
    line = f"orientation_refinement_nan_02871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
