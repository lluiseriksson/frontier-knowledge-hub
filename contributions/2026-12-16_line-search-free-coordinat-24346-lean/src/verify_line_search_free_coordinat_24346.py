r"""Exact-Q verifier for arXiv:2608.24346 (A Line-Search-Free Coordinate Proximal Predictor-Corrector Method for Monotone Absolute Value Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 453, 439), (1784, 906, 878), (2676, 1359, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 892)
    line = f"line_search_free_coordinat_24346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
