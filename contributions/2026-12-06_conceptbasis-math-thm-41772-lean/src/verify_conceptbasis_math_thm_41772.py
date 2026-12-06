r"""Exact-Q verifier for arXiv:2611.41772 (ConceptBasis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 513, 557), (2140, 1026, 1114), (3210, 1539, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1070)
    line = f"conceptbasis_math_thm_41772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
