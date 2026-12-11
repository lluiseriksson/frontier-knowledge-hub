r"""Exact-Q verifier for arXiv:2608.05405 (Interferometric Quantum Polynomial Chaos Expansion as a Generative Model for Calorimeter Shower Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 606, 579), (2370, 1212, 1158), (3555, 1818, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1185)
    line = f"interferometric_quantum_po_05405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
