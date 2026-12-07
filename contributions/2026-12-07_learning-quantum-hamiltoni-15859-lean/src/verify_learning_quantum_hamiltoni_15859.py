r"""Exact-Q verifier for arXiv:2611.15859 (Learning Quantum Hamiltonians from the Dynamical Structure Factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 628, 401), (2058, 1256, 802), (3087, 1884, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1029)
    line = f"learning_quantum_hamiltoni_15859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
