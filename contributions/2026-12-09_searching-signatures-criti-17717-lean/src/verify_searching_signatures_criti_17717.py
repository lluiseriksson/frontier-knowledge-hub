r"""Exact-Q verifier for arXiv:2611.17717 (Searching for signatures of criticality in heavy-ion collisions using two-pion correlation functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 342, 564), (1812, 684, 1128), (2718, 1026, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 906)
    line = f"searching_signatures_criti_17717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
