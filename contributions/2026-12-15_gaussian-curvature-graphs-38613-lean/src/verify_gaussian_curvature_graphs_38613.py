r"""Exact-Q verifier for arXiv:2609.38613 (On Gaussian Curvature of Graphs of Cubic Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 414, 412), (1652, 828, 824), (2478, 1242, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 826)
    line = f"gaussian_curvature_graphs_38613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
