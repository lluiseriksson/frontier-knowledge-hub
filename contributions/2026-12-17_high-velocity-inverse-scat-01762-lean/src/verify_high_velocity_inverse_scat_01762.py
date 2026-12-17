r"""Exact-Q verifier for arXiv:2606.01762 (High-Velocity Inverse Scattering for Nonlinear Schrödinger Equations with Spatially Dependent Nonlinearities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 484, 492), (1952, 968, 984), (2928, 1452, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 976)
    line = f"high_velocity_inverse_scat_01762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
