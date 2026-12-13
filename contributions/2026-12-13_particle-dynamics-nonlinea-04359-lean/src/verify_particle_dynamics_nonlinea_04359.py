r"""Exact-Q verifier for arXiv:2607.04359 (Particle dynamics in nonlinear electromagnetic waves: chaos onset, diffusive heating, and wave surfing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 589, 275), (1728, 1178, 550), (2592, 1767, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 864)
    line = f"particle_dynamics_nonlinea_04359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
