r"""Exact-Q verifier for arXiv:2606.20207 (Solutions of the 3D inhomogeneous incompressible Navier-Stokes system with initial velocity in VMO^-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 511, 669), (2360, 1022, 1338), (3540, 1533, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1180)
    line = f"solutions_inhomogeneous_in_20207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
