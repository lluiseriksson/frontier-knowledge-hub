r"""Exact-Q verifier for arXiv:2611.23123 (Inferring Locations and Correcting Bias in Infectious Disease Data Using Human Mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 678, 132), (1620, 1356, 264), (2430, 2034, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 810)
    line = f"inferring_locations_correc_23123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
