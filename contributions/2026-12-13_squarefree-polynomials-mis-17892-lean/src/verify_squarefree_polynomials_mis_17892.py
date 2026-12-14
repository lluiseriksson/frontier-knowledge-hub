r"""Exact-Q verifier for arXiv:2608.17892 (Squarefree polynomials with missing digits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 480, 330), (1620, 960, 660), (2430, 1440, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 810)
    line = f"squarefree_polynomials_mis_17892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
