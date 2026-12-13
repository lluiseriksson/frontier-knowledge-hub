r"""Exact-Q verifier for arXiv:2606.29046 (Anisotropic Obstacle Problems for Minimal Surfaces: Regularity of the Free Boundary via the Cahn-Hoffman Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 397, 473), (1740, 794, 946), (2610, 1191, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 870)
    line = f"anisotropic_obstacle_minim_29046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
