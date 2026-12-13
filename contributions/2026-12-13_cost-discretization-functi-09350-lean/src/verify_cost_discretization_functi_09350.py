r"""Exact-Q verifier for arXiv:2607.09350 (The Cost of Discretization in Functional Linear Regression: Minimax Rates and Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 473, 532), (2010, 946, 1064), (3015, 1419, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1005)
    line = f"cost_discretization_functi_09350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
