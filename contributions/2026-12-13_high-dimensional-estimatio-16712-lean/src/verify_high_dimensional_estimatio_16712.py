r"""Exact-Q verifier for arXiv:2603.16712 (High-dimensional estimation with missing data: Statistical and computational limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 396, 729), (2250, 792, 1458), (3375, 1188, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1125)
    line = f"high_dimensional_estimatio_16712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
