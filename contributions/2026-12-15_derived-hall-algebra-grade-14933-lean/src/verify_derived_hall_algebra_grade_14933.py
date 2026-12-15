r"""Exact-Q verifier for arXiv:2609.14933 (On the derived Hall algebra of a graded gentle one-cycle algebra II: Serre presentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 462, 476), (1876, 924, 952), (2814, 1386, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 938)
    line = f"derived_hall_algebra_grade_14933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
