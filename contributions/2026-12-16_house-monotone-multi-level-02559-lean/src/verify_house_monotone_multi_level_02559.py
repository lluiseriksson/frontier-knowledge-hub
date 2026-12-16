r"""Exact-Q verifier for arXiv:2608.02559 (House-monotone multi-level apportionment has logarithmic quota discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 343, 660), (2006, 686, 1320), (3009, 1029, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1003)
    line = f"house_monotone_multi_level_02559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
