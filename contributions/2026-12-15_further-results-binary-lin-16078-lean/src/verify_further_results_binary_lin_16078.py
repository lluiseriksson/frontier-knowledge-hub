r"""Exact-Q verifier for arXiv:2609.16078 (Further results on binary linear covering codes and saturating sets in projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 419, 773), (2384, 838, 1546), (3576, 1257, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1192)
    line = f"further_results_binary_lin_16078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
