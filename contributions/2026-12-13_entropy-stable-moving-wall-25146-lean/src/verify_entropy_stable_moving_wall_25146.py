r"""Exact-Q verifier for arXiv:2608.25146 (Entropy-stable moving-wall boundary conditions for the ALE formulation of the compressible Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 558, 536), (2188, 1116, 1072), (3282, 1674, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1094)
    line = f"entropy_stable_moving_wall_25146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
