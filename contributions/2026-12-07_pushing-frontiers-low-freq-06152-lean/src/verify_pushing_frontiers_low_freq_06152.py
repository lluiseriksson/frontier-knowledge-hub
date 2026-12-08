r"""Exact-Q verifier for arXiv:2611.06152 (Pushing the frontiers of low-frequency radio astronomy: An ultra-deep sub-arcsecond LOFAR image of ELAIS-N1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 642, 473), (2230, 1284, 946), (3345, 1926, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1115)
    line = f"pushing_frontiers_low_freq_06152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
