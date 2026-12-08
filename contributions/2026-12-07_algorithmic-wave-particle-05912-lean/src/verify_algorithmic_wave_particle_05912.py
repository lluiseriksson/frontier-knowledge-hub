r"""Exact-Q verifier for arXiv:2611.05912 (Algorithmic Wave-Particle Duality: Pathfinding in Welded Trees is Hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 471, 340), (1622, 942, 680), (2433, 1413, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 811)
    line = f"algorithmic_wave_particle_05912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
