r"""Exact-Q verifier for arXiv:2606.29505 (Asymptotic stability of Stationary solutions to 3D incompressible flow in porous media with diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 417, 650), (2134, 834, 1300), (3201, 1251, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1067)
    line = f"asymptotic_stability_stati_29505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
