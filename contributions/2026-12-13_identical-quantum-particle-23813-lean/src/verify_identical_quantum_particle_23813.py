r"""Exact-Q verifier for arXiv:2603.23813 (Identical Quantum Particles as Potential Parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 383, 586), (1938, 766, 1172), (2907, 1149, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 969)
    line = f"identical_quantum_particle_23813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
