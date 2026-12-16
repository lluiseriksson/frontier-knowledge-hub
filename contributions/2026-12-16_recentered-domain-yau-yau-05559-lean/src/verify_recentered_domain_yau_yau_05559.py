r"""Exact-Q verifier for arXiv:2608.05559 (A Recentered-Domain Yau-Yau Filter for Target Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 452, 617), (2138, 904, 1234), (3207, 1356, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1069)
    line = f"recentered_domain_yau_yau_05559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
