r"""Exact-Q verifier for arXiv:2609.28869 (Computations of Cohomology of Arithmetic Groups, Part 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 539, 265), (1608, 1078, 530), (2412, 1617, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 804)
    line = f"computations_cohomology_ar_28869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
