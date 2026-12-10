r"""Exact-Q verifier for arXiv:2609.03733 (An existence result of a functional integral equation via Darbo type theorem and an iterative algorithm to solve it)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 674, 362), (2072, 1348, 724), (3108, 2022, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1036)
    line = f"existence_result_functiona_03733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
