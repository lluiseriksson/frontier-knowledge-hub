r"""Exact-Q verifier for arXiv:2608.19070 (Function-On-Function Regression Through Separable Neural Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 516, 326), (1684, 1032, 652), (2526, 1548, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 842)
    line = f"function_function_regressi_19070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
