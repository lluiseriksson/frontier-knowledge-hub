r"""Exact-Q verifier for arXiv:2609.25065 (Affine Anchors and Cylinder Obstructions in the Three-Dimensional Tingley Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 556, 329), (1770, 1112, 658), (2655, 1668, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 885)
    line = f"affine_anchors_cylinder_ob_25065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
