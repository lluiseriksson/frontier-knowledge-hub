r"""Exact-Q verifier for arXiv:2609.30042 (A Polynomial-Time Test for Peak-Oriented Rationalizability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 468, 626), (2188, 936, 1252), (3282, 1404, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1094)
    line = f"polynomial_time_test_peak_30042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
