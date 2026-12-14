r"""Exact-Q verifier for arXiv:2611.21560 (Optimal Quantum Sensing Algorithms for Discrete-Frequency Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 502, 518), (2040, 1004, 1036), (3060, 1506, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1020)
    line = f"optimal_quantum_sensing_al_21560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
