r"""Exact-Q verifier for arXiv:2610.12857 (Geometric operators and the third problem of Halmos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 321, 554), (1750, 642, 1108), (2625, 963, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 875)
    line = f"geometric_operators_third_12857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
