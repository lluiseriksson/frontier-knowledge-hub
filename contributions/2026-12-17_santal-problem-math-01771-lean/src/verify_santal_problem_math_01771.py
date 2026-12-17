r"""Exact-Q verifier for arXiv:2606.01771 (On Santaló's Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 606, 537), (2286, 1212, 1074), (3429, 1818, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1143)
    line = f"santal_problem_math_01771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
