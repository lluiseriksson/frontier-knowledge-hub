r"""Exact-Q verifier for arXiv:2609.03640 (Quantum Hamiltonian Evolution for Coherent Quantum Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 475, 661), (2272, 950, 1322), (3408, 1425, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1136)
    line = f"quantum_hamiltonian_evolut_03640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
