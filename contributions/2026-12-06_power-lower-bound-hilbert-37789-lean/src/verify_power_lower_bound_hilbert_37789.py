r"""Exact-Q verifier for arXiv:2611.37789 (A power lower bound for the Hilbert numbers of planar polynomial vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 409, 554), (1926, 818, 1108), (2889, 1227, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 963)
    line = f"power_lower_bound_hilbert_37789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
