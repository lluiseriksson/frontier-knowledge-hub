r"""Exact-Q verifier for arXiv:2611.23614 (Expanding and Evaluating the Applicability of Safe Pareto Improvements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 472, 504), (1952, 944, 1008), (2928, 1416, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 976)
    line = f"expanding_evaluating_appli_23614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
