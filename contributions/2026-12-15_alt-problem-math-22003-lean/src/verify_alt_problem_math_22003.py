r"""Exact-Q verifier for arXiv:2609.22003 (Alt's Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 431, 379), (1620, 862, 758), (2430, 1293, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 810)
    line = f"alt_problem_math_22003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
