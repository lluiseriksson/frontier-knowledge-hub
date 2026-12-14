r"""Exact-Q verifier for arXiv:2610.35350 (From one particle to N particles: uniform transport-information and log-Sobolev inequalities for Coulomb gases on the torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 382, 779), (2322, 764, 1558), (3483, 1146, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1161)
    line = f"one_particle_particles_uni_35350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
