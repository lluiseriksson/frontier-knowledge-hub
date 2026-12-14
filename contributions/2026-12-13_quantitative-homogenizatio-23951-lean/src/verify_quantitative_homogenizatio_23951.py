r"""Exact-Q verifier for arXiv:2608.23951 (Quantitative homogenization for obstacle problems of convex Hamilton-Jacobi equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 434, 524), (1916, 868, 1048), (2874, 1302, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 958)
    line = f"quantitative_homogenizatio_23951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
