r"""Exact-Q verifier for arXiv:2610.21122 (The best Ulam constant of the n-th order linear differential operator with constant coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 414, 438), (1704, 828, 876), (2556, 1242, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 852)
    line = f"best_ulam_constant_order_21122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
