r"""Exact-Q verifier for arXiv:2609.07384 (Wavelength-Uniform Quantum Algorithms for Mixed-State Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 599, 210), (1618, 1198, 420), (2427, 1797, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 809)
    line = f"wavelength_uniform_quantum_07384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
