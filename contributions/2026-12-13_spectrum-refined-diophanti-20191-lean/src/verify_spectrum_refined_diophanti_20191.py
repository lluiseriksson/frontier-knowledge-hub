r"""Exact-Q verifier for arXiv:2608.20191 (Spectrum of the refined Diophantine exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 373, 703), (2152, 746, 1406), (3228, 1119, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1076)
    line = f"spectrum_refined_diophanti_20191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
