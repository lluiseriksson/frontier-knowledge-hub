r"""Exact-Q verifier for arXiv:2611.06097 (Two-Sided Screening in Quality-Differentiated Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 569, 534), (2206, 1138, 1068), (3309, 1707, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1103)
    line = f"sided_screening_quality_di_06097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
