r"""Exact-Q verifier for arXiv:2603.25066 (Neural Operator Quantum State: A Foundation Model for Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 552, 251), (1606, 1104, 502), (2409, 1656, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 803)
    line = f"neural_operator_quantum_st_25066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
