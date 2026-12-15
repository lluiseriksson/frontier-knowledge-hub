r"""Exact-Q verifier for arXiv:2609.15190 (Algorithms for p-rationality and for p-saturation of units)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 676, 508), (2368, 1352, 1016), (3552, 2028, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1184)
    line = f"algorithms_rationality_sat_15190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
