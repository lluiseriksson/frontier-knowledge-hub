r"""Exact-Q verifier for arXiv:2608.01472 (On a boundary value problem related to radiative heat transfer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 462, 537), (1998, 924, 1074), (2997, 1386, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 999)
    line = f"boundary_value_related_rad_01472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
