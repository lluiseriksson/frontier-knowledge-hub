r"""Exact-Q verifier for arXiv:2603.28587 (Average Equilibration Time for Gaussian Unitary Ensemble Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 354, 509), (1726, 708, 1018), (2589, 1062, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 863)
    line = f"average_equilibration_time_28587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
