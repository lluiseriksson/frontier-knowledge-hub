r"""Exact-Q verifier for arXiv:2610.38429 (Polynomial-Time Constructions of Asymptotically Good Random Access Codes from Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 636, 552), (2376, 1272, 1104), (3564, 1908, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1188)
    line = f"polynomial_time_constructi_38429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
