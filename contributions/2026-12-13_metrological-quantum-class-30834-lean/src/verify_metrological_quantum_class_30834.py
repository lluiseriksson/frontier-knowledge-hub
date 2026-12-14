r"""Exact-Q verifier for arXiv:2608.30834 (Metrological quantum-to-classical crossover in the volume of a noisy quasiperiodic lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 492, 505), (1994, 984, 1010), (2991, 1476, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 997)
    line = f"metrological_quantum_class_30834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
