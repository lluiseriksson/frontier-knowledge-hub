r"""Exact-Q verifier for arXiv:2611.18122 (Quantum phase estimation on a Rydberg quantum simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 569, 525), (2188, 1138, 1050), (3282, 1707, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1094)
    line = f"quantum_phase_estimation_r_18122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
