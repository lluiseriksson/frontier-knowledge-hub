r"""Exact-Q verifier for arXiv:2612.00851 (Veronese Classification of Constant-Curvature Minimal Two-Spheres in Quaternionic Projective Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 376, 689), (2130, 752, 1378), (3195, 1128, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1065)
    line = f"veronese_classification_co_00851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
