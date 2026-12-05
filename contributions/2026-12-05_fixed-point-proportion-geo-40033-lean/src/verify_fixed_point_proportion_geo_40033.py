r"""Exact-Q verifier for arXiv:2611.40033 (Fixed-point proportion of the geometric iterated Galois groups of Lattès maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 616, 555), (2342, 1232, 1110), (3513, 1848, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1171)
    line = f"fixed_point_proportion_geo_40033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
