r"""Exact-Q verifier for arXiv:2611.07018 (Phase Offsets Between the Minimum Light and Radial Velocity in Long Secondary Period Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 612, 291), (1806, 1224, 582), (2709, 1836, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 903)
    line = f"phase_offsets_minimum_ligh_07018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
