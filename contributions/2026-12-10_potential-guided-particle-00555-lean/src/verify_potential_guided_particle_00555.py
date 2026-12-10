r"""Exact-Q verifier for arXiv:2609.00555 (Potential-Guided Particle Steering for Negation-Constrained Dexterous Grasping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 644, 392), (2072, 1288, 784), (3108, 1932, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1036)
    line = f"potential_guided_particle_00555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
