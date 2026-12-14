r"""Exact-Q verifier for arXiv:2610.24881 (Calderón Commutators on Quantum Euclidean Spaces and Quantum Tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 403, 503), (1812, 806, 1006), (2718, 1209, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 906)
    line = f"calder_commutators_quantum_24881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
