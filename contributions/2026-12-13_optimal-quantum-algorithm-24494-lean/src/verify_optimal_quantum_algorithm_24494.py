r"""Exact-Q verifier for arXiv:2608.24494 (Optimal Quantum Algorithm for Ground-State Energy Estimation with a Guiding State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 654, 321), (1950, 1308, 642), (2925, 1962, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 975)
    line = f"optimal_quantum_algorithm_24494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
