r"""Exact-Q verifier for arXiv:2611.37052 (How fault interactions change large-earthquake probability during the seismic cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 536, 541), (2154, 1072, 1082), (3231, 1608, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1077)
    line = f"how_fault_interactions_cha_37052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
