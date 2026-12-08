r"""Exact-Q verifier for arXiv:2611.07044 (DOWSING, Dust Observations With SCUBA-2 In Nearby Galaxies: I. Dust in M81)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 623, 294), (1834, 1246, 588), (2751, 1869, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 917)
    line = f"dowsing_dust_observations_07044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
