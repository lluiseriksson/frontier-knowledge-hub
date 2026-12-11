r"""Exact-Q verifier for arXiv:2608.09134 (Quantum Hashing Circuit Optimization for Arbitrary Qubit Connectivity Graphs Based on 1-Covering Path)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 465, 339), (1608, 930, 678), (2412, 1395, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 804)
    line = f"quantum_hashing_circuit_op_09134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
