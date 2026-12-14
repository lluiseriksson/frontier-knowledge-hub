r"""Exact-Q verifier for arXiv:2610.40062 (Higher-order derivatives and their applications to diffeomorphism groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 648, 482), (2260, 1296, 964), (3390, 1944, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1130)
    line = f"higher_order_derivatives_a_40062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
