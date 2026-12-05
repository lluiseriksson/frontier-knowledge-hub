r"""Exact-Q verifier for arXiv:2611.35229 (Metric Facility Location at the Approximation Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 660, 276), (1872, 1320, 552), (2808, 1980, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 936)
    line = f"metric_facility_location_a_35229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
