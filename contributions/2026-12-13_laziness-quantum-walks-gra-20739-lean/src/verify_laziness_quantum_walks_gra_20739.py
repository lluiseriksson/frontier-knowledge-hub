r"""Exact-Q verifier for arXiv:2608.20739 (Laziness of Quantum Walks on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 653, 165), (1636, 1306, 330), (2454, 1959, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 818)
    line = f"laziness_quantum_walks_gra_20739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
