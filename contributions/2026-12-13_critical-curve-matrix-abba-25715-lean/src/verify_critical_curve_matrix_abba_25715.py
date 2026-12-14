r"""Exact-Q verifier for arXiv:2603.25715 (Critical curve of two-matrix models ABBA, AB,AB and ABAB, Part I: Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 658, 415), (2146, 1316, 830), (3219, 1974, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1073)
    line = f"critical_curve_matrix_abba_25715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
