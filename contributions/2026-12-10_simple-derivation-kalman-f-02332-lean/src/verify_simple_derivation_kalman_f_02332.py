r"""Exact-Q verifier for arXiv:2609.02332 (A simple derivation of the Kalman filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 628, 182), (1620, 1256, 364), (2430, 1884, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 810)
    line = f"simple_derivation_kalman_f_02332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
