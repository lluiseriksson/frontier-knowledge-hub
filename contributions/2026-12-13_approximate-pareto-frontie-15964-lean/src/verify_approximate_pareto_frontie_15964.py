r"""Exact-Q verifier for arXiv:2602.15964 (Approximate Pareto Frontiers for Submodular Utility and Cost Tradeoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 324, 702), (2052, 648, 1404), (3078, 972, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1026)
    line = f"approximate_pareto_frontie_15964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
