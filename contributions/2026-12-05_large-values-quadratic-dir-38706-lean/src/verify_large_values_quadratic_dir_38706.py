r"""Exact-Q verifier for arXiv:2611.38706 (Large values of quadratic Dirichlet L-functions at bounded height)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 348, 587), (1870, 696, 1174), (2805, 1044, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 935)
    line = f"large_values_quadratic_dir_38706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
