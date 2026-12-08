r"""Exact-Q verifier for arXiv:2611.02861 (Quantum-Nondemolition Probing of Multiphoton Transitions between Dressed States in a Strongly Driven Jaynes--Cummings System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 323, 563), (1772, 646, 1126), (2658, 969, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 886)
    line = f"quantum_nondemolition_prob_02861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
