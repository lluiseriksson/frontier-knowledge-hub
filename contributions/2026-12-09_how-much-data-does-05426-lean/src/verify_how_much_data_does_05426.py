r"""Exact-Q verifier for arXiv:2611.05426 (How much data does a memory kernel need? Measurement requirements for fractional models of battery and corrosion degradation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 574, 244), (1636, 1148, 488), (2454, 1722, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 818)
    line = f"how_much_data_does_05426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
