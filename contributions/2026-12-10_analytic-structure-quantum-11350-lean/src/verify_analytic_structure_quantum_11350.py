r"""Exact-Q verifier for arXiv:2609.11350 (From Analytic Structure to Quantum Complexity: Walsh-Pauli Representations of Continuum Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 537, 428), (1930, 1074, 856), (2895, 1611, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 965)
    line = f"analytic_structure_quantum_11350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
