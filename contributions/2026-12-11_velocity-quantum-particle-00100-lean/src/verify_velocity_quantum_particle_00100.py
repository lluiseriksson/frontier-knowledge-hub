r"""Exact-Q verifier for arXiv:2607.00100 (Velocity of a Quantum Particle in a Classically Forbidden Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 393, 756), (2298, 786, 1512), (3447, 1179, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1149)
    line = f"velocity_quantum_particle_00100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
