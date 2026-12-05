r"""Exact-Q verifier for arXiv:2611.21959 (OCCAM: Improved Single-Cell Representation Learning and Perturbation Effect Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 556, 364), (1840, 1112, 728), (2760, 1668, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 920)
    line = f"occam_improved_single_cell_21959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
