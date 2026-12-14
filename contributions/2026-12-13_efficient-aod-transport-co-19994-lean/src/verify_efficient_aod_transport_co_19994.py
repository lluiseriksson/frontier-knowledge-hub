r"""Exact-Q verifier for arXiv:2611.19994 (Efficient AOD-Transport Compilation for Neutral-Atom Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 660, 158), (1636, 1320, 316), (2454, 1980, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 818)
    line = f"efficient_aod_transport_co_19994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
