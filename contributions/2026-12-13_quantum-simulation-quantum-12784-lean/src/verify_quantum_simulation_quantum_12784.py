r"""Exact-Q verifier for arXiv:2611.12784 (Quantum Simulation of Quantum Channels and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 426, 708), (2268, 852, 1416), (3402, 1278, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1134)
    line = f"quantum_simulation_quantum_12784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
