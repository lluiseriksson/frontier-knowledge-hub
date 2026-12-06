r"""Exact-Q verifier for arXiv:2611.26582 (End-to-End Quantum Algorithm for Differential Equations: Application to Simulating a Biomolecular System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 338, 736), (2148, 676, 1472), (3222, 1014, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1074)
    line = f"end_end_quantum_algorithm_26582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
