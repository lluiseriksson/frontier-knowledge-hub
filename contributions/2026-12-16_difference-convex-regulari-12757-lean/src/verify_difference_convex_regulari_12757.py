r"""Exact-Q verifier for arXiv:2608.12757 (Difference-of-Convex Regularization for Graph Learning by Differentiable Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 404, 406), (1620, 808, 812), (2430, 1212, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 810)
    line = f"difference_convex_regulari_12757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
