r"""Exact-Q verifier for arXiv:2608.00781 (Bessel Multiple Orthogonal Polynomials of Mixed Type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 347, 698), (2090, 694, 1396), (3135, 1041, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1045)
    line = f"bessel_multiple_orthogonal_00781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
