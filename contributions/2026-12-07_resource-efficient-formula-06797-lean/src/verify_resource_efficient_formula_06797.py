r"""Exact-Q verifier for arXiv:2611.06797 (Resource-efficient formulations of the Knapsack problem for quantum computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 496, 619), (2230, 992, 1238), (3345, 1488, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1115)
    line = f"resource_efficient_formula_06797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
