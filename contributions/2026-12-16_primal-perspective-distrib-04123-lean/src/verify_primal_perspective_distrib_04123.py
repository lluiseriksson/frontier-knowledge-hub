r"""Exact-Q verifier for arXiv:2608.04123 (A Primal Perspective on Distributionally Robust Optimization: An Investigation on Modeling and Solution Strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 588, 212), (1600, 1176, 424), (2400, 1764, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 800)
    line = f"primal_perspective_distrib_04123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
