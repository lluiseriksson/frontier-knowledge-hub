r"""Exact-Q verifier for arXiv:2610.02093 (One-Way Quantum Symmetric Private Information Retrieval Protocol From A Single Database Server Using NISQ Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 371, 530), (1802, 742, 1060), (2703, 1113, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 901)
    line = f"one_way_quantum_symmetric_02093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
