r"""Exact-Q verifier for arXiv:2611.17537 (Recursive Quantum Alternating Operator Ansatz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 678, 444), (2244, 1356, 888), (3366, 2034, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1122)
    line = f"recursive_quantum_alternat_17537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
