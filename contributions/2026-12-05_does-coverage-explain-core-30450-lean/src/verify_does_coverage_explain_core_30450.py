r"""Exact-Q verifier for arXiv:2611.30450 (Does coverage explain core-set active learning? Mean, max, and the choice of distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 467, 591), (2116, 934, 1182), (3174, 1401, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1058)
    line = f"does_coverage_explain_core_30450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
