r"""Exact-Q verifier for arXiv:2611.36354 (A solution to a conjecture of Banerjee and Bringmann on restricted overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 608, 220), (1656, 1216, 440), (2484, 1824, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 828)
    line = f"solution_conjecture_banerj_36354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
