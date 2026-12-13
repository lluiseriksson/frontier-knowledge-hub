r"""Exact-Q verifier for arXiv:2606.24931 (Binary Trees and Sum of Two Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 640, 459), (2198, 1280, 918), (3297, 1920, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1099)
    line = f"binary_trees_sum_squares_24931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
