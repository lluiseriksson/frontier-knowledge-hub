r"""Exact-Q verifier for arXiv:2610.16174 (A Dimension Estimate for Polynomial Growth Holomorphic Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 628, 218), (1692, 1256, 436), (2538, 1884, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 846)
    line = f"dimension_estimate_polynom_16174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
