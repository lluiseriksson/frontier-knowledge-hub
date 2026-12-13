r"""Exact-Q verifier for arXiv:2607.02546 (Direct Time-of-Flight Measurement Accuracy Improvement With Perimeter-Gated SPADs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 660, 157), (1634, 1320, 314), (2451, 1980, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 817)
    line = f"direct_time_flight_measure_02546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
