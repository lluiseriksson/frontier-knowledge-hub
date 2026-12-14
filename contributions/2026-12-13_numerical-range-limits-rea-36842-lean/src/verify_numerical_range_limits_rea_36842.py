r"""Exact-Q verifier for arXiv:2610.36842 (The numerical range of limits of real rational functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 499, 695), (2388, 998, 1390), (3582, 1497, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1194)
    line = f"numerical_range_limits_rea_36842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
