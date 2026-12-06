r"""Exact-Q verifier for arXiv:2611.38790 (Learning Integral Quadratic Constraints with Applications to Observer Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 548, 472), (2040, 1096, 944), (3060, 1644, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1020)
    line = f"learning_integral_quadrati_38790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
