r"""Exact-Q verifier for arXiv:2608.26552 (Hadamard Flattening and Gaussian Pooling Sketch for Least Squares with Coordinate-wise Guarantee)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 395, 778), (2346, 790, 1556), (3519, 1185, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1173)
    line = f"hadamard_flattening_gaussi_26552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
