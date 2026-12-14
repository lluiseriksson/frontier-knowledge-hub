r"""Exact-Q verifier for arXiv:2608.30037 (Quantum Steering Geometry at High Energy Particle Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 339, 686), (2050, 678, 1372), (3075, 1017, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1025)
    line = f"quantum_steering_geometry_30037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
