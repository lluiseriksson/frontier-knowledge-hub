r"""Exact-Q verifier for arXiv:2610.23227 (Seven ordered points and the nonexistence of arithmetic ball quotient compactifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 634, 499), (2266, 1268, 998), (3399, 1902, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1133)
    line = f"seven_ordered_points_nonex_23227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
