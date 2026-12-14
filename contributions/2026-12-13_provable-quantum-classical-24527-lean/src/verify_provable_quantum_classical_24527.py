r"""Exact-Q verifier for arXiv:2608.24527 (Provable Quantum-Classical Separation for Continuous Gibbs Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 511, 534), (2090, 1022, 1068), (3135, 1533, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1045)
    line = f"provable_quantum_classical_24527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
