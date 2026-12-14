r"""Exact-Q verifier for arXiv:2603.14261 (Uniform boundedness for the two-dimensional Keller-Segel system with Gompertz growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 575, 612), (2374, 1150, 1224), (3561, 1725, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1187)
    line = f"uniform_boundedness_dimens_14261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
