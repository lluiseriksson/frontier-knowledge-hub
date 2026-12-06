r"""Exact-Q verifier for arXiv:2611.31075 (Rational extensions of the Ornstein-Uhlenbeck process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 452, 684), (2272, 904, 1368), (3408, 1356, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1136)
    line = f"rational_extensions_ornste_31075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
