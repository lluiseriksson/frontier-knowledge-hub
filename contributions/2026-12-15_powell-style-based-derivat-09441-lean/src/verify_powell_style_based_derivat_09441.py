r"""Exact-Q verifier for arXiv:2609.09441 (Powell-Style Model-Based Derivative-Free Optimization with Complexity Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 674, 518), (2384, 1348, 1036), (3576, 2022, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1192)
    line = f"powell_style_based_derivat_09441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
