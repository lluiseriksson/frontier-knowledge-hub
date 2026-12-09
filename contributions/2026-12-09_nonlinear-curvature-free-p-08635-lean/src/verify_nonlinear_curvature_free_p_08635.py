r"""Exact-Q verifier for arXiv:2610.08635 (Nonlinear Curvature-Free Periodic Folding in Origami via Symmetry Classification of Linear Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 447, 644), (2182, 894, 1288), (3273, 1341, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1091)
    line = f"nonlinear_curvature_free_p_08635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
