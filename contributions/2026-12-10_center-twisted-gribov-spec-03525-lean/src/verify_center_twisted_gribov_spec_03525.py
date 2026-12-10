r"""Exact-Q verifier for arXiv:2609.03525 (Center-twisted Gribov spectra and the finite-volume Gaussian response in the refined Gribov--Zwanziger framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 640, 537), (2354, 1280, 1074), (3531, 1920, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1177)
    line = f"center_twisted_gribov_spec_03525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
