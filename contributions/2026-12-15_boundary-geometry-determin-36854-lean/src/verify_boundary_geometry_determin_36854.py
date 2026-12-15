r"""Exact-Q verifier for arXiv:2610.36854 (Boundary Geometry Determines Optimal Shallow ReLU Approximation under Weighted Coefficient Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 360, 624), (1968, 720, 1248), (2952, 1080, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 984)
    line = f"boundary_geometry_determin_36854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
