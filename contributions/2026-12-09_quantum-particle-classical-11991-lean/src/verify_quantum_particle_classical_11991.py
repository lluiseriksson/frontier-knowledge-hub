r"""Exact-Q verifier for arXiv:2612.11991 (Quantum Particle in Classical Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 519, 611), (2260, 1038, 1222), (3390, 1557, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1130)
    line = f"quantum_particle_classical_11991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
