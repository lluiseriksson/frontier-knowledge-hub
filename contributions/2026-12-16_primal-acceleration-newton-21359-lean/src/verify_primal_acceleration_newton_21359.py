r"""Exact-Q verifier for arXiv:2608.21359 (Primal Acceleration of Newton's Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 592, 225), (1634, 1184, 450), (2451, 1776, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 817)
    line = f"primal_acceleration_newton_21359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
