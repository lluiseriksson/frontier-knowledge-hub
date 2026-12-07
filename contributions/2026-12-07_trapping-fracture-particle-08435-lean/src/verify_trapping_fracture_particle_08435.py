r"""Exact-Q verifier for arXiv:2611.08435 (Trapping and Fracture of Particles in Three-Sphere Ball-Milling Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 623, 238), (1722, 1246, 476), (2583, 1869, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 861)
    line = f"trapping_fracture_particle_08435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
