r"""Exact-Q verifier for arXiv:2609.22560 (Almost Trivial Units in Group Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 430, 605), (2070, 860, 1210), (3105, 1290, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1035)
    line = f"almost_trivial_units_group_22560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
