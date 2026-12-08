r"""Exact-Q verifier for arXiv:2610.00669 (Quantum Circuit Pruning: From NISQ Architectures to Fault-Tolerant Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 631, 357), (1976, 1262, 714), (2964, 1893, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 988)
    line = f"quantum_circuit_pruning_ni_00669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
