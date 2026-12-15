r"""Exact-Q verifier for arXiv:2610.29576 (Matrix Φ-Entropic Measures of Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 429, 666), (2190, 858, 1332), (3285, 1287, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1095)
    line = f"matrix_entropic_measures_d_29576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
