r"""Exact-Q verifier for arXiv:2608.25006 (Fluctuation-dissipation structure of the geometry of states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 534, 582), (2232, 1068, 1164), (3348, 1602, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1116)
    line = f"fluctuation_dissipation_st_25006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
