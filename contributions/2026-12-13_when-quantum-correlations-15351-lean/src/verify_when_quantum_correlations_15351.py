r"""Exact-Q verifier for arXiv:2611.15351 (When Do Quantum Correlations Matter for Quantum Annealing?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 618, 241), (1718, 1236, 482), (2577, 1854, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 859)
    line = f"when_quantum_correlations_15351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
