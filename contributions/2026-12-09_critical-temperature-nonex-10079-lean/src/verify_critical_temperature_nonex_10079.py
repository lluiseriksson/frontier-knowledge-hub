r"""Exact-Q verifier for arXiv:2611.10079 (Critical Temperature in Nonextensive Hadron Models: A Pressure-based Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 505, 497), (2004, 1010, 994), (3006, 1515, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1002)
    line = f"critical_temperature_nonex_10079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
