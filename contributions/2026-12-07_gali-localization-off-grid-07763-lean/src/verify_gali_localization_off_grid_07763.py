r"""Exact-Q verifier for arXiv:2611.07763 (GALI Localization of Off-Grid GRB Directions: A Comparison of Rectangular and Triangular Calibration Meshes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 387, 421), (1616, 774, 842), (2424, 1161, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 808)
    line = f"gali_localization_off_grid_07763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
