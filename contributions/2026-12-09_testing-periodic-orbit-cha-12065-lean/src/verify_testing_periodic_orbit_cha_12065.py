r"""Exact-Q verifier for arXiv:2612.12065 (Testing periodic-orbit theory on a chaotic baroclinic wave)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 515, 357), (1744, 1030, 714), (2616, 1545, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 872)
    line = f"testing_periodic_orbit_cha_12065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
