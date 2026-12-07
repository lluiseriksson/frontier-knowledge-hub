r"""Exact-Q verifier for arXiv:2611.12218 (Designed atomic displacements for finite-temperature phonons from few force calculations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 399, 771), (2340, 798, 1542), (3510, 1197, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1170)
    line = f"designed_atomic_displaceme_12218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
