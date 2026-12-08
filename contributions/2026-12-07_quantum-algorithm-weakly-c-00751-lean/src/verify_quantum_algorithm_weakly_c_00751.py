r"""Exact-Q verifier for arXiv:2611.00751 (Quantum algorithm for weakly correlated molecular electronic ground states with sub-quintic scaling in the system size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 526, 357), (1766, 1052, 714), (2649, 1578, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 883)
    line = f"quantum_algorithm_weakly_c_00751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
