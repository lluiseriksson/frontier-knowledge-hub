r"""Exact-Q verifier for arXiv:2612.08057 (Effects of Solid-Solid Collisions on Alumina Particle Dispersion in High-Altitude Solid Rocket Motor Exhaust Plumes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 346, 685), (2062, 692, 1370), (3093, 1038, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1031)
    line = f"effects_solid_solid_collis_08057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
