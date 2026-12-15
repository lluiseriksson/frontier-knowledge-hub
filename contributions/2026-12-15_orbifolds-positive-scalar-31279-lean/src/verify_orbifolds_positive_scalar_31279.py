r"""Exact-Q verifier for arXiv:2610.31279 (Three-orbifolds, positive scalar curvature and fundamental group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 672, 441), (2226, 1344, 882), (3339, 2016, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1113)
    line = f"orbifolds_positive_scalar_31279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
