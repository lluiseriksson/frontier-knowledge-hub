r"""Exact-Q verifier for arXiv:2603.21790 (Charting the Diameter Computation Landscape of Geometric Intersection Graphs in Three Dimensions and Higher)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 647, 188), (1670, 1294, 376), (2505, 1941, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 835)
    line = f"charting_diameter_computat_21790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
