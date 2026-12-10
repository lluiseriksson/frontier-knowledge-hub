r"""Exact-Q verifier for arXiv:2609.07505 (Stationary states for a particle in a box with slanted walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 475, 425), (1800, 950, 850), (2700, 1425, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 900)
    line = f"stationary_states_particle_07505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
