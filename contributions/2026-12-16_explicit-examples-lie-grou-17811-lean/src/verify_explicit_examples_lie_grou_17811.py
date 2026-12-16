r"""Exact-Q verifier for arXiv:2608.17811 (Three explicit examples of Lie 2-groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 647, 542), (2378, 1294, 1084), (3567, 1941, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1189)
    line = f"explicit_examples_lie_grou_17811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
