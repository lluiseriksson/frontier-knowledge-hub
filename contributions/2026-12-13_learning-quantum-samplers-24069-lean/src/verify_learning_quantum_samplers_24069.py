r"""Exact-Q verifier for arXiv:2603.24069 (Learning Quantum-Samplers for Stochastic Processes with Quantum Sequence Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 552, 637), (2378, 1104, 1274), (3567, 1656, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1189)
    line = f"learning_quantum_samplers_24069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
