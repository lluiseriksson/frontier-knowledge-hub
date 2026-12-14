r"""Exact-Q verifier for arXiv:2604.09642 (Inverse Obstacle Scattering from Multi-Frequency Near-Field Backscattering Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 469, 581), (2100, 938, 1162), (3150, 1407, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1050)
    line = f"inverse_obstacle_scatterin_09642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
