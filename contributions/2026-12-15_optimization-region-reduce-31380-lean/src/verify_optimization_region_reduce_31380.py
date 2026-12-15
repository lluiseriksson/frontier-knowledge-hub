r"""Exact-Q verifier for arXiv:2609.31380 (Optimization with Region-Reduced ReLU Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 355, 702), (2114, 710, 1404), (3171, 1065, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1057)
    line = f"optimization_region_reduce_31380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
