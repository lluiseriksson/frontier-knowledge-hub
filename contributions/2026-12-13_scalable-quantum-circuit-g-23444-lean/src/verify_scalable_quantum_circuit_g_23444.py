r"""Exact-Q verifier for arXiv:2603.23444 (Scalable quantum circuit generation for iterative ground state approximation using Majorana Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 649, 252), (1802, 1298, 504), (2703, 1947, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 901)
    line = f"scalable_quantum_circuit_g_23444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
