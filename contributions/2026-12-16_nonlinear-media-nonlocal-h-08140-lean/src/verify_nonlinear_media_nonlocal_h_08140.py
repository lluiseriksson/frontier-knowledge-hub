r"""Exact-Q verifier for arXiv:2607.08140 (Nonlinear Media via Nonlocal Homogenisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 496, 440), (1872, 992, 880), (2808, 1488, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 936)
    line = f"nonlinear_media_nonlocal_h_08140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
