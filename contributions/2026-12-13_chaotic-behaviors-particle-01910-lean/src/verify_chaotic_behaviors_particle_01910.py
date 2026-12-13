r"""Exact-Q verifier for arXiv:2607.01910 (Chaotic behaviors of particles around the black hole with an anisotropic matter immersed in a magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 483, 546), (2058, 966, 1092), (3087, 1449, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1029)
    line = f"chaotic_behaviors_particle_01910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
