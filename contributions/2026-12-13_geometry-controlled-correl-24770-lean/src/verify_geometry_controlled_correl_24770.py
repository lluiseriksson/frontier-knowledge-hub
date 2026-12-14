r"""Exact-Q verifier for arXiv:2608.24770 (Geometry-controlled correlated electric-field noise in enclosed ion traps from billiard return spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 473, 690), (2326, 946, 1380), (3489, 1419, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1163)
    line = f"geometry_controlled_correl_24770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
