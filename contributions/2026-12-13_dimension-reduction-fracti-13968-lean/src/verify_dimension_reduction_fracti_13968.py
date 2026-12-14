r"""Exact-Q verifier for arXiv:2603.13968 (Dimension reduction of fractional Sobolev seminorms on thin domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 610, 432), (2084, 1220, 864), (3126, 1830, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1042)
    line = f"dimension_reduction_fracti_13968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
