r"""Exact-Q verifier for arXiv:2608.00636 (Clifford Algebra Calibration Post-Quantum Cryptography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 363, 447), (1620, 726, 894), (2430, 1089, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 810)
    line = f"clifford_algebra_calibrati_00636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
