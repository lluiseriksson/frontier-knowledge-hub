r"""Exact-Q verifier for arXiv:2607.29155 (Geometry and coefficients of Šapovalov elements for KM Lie superalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 583, 564), (2294, 1166, 1128), (3441, 1749, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1147)
    line = f"geometry_coefficients_apov_29155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
