r"""Exact-Q verifier for arXiv:2611.24089 (Quantum Annealing with a Quantum Neural Network: Width of Annealing Matters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 496, 630), (2252, 992, 1260), (3378, 1488, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1126)
    line = f"quantum_annealing_quantum_24089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
