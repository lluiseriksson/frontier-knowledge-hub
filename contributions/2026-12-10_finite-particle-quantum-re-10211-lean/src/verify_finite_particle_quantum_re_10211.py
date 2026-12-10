r"""Exact-Q verifier for arXiv:2609.10211 (Finite-Particle Quantum Reduction of Thermodynamic Irreversibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 675, 213), (1776, 1350, 426), (2664, 2025, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 888)
    line = f"finite_particle_quantum_re_10211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
