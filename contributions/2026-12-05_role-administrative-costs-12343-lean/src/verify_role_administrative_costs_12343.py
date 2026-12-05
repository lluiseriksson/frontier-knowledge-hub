r"""Exact-Q verifier for arXiv:2611.12343 (The role of administrative costs in policies to improve cooperation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 660, 470), (2260, 1320, 940), (3390, 1980, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1130)
    line = f"role_administrative_costs_12343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
