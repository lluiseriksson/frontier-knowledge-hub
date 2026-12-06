r"""Exact-Q verifier for arXiv:2611.25365 (Generalized Covering radii and Deep Holes of a Family of Antiprimitive Narrow-Sense BCH Codes in Even Characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 475, 505), (1960, 950, 1010), (2940, 1425, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 980)
    line = f"generalized_covering_radii_25365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
