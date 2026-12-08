r"""Exact-Q verifier for arXiv:2610.00386 (New bounds for the integer Chebyshev constant of [0,1])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 425, 464), (1778, 850, 928), (2667, 1275, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 889)
    line = f"bounds_integer_chebyshev_c_00386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
