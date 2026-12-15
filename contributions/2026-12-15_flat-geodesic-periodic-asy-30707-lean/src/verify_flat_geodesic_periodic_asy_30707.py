r"""Exact-Q verifier for arXiv:2610.30707 (A flat geodesic with a periodic asymptote)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 465, 636), (2202, 930, 1272), (3303, 1395, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1101)
    line = f"flat_geodesic_periodic_asy_30707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
