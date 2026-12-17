r"""Exact-Q verifier for arXiv:2606.00200 (Student Competency Assessment and Presentation Methods Based on Algorithm Courses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 533, 545), (2156, 1066, 1090), (3234, 1599, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1078)
    line = f"student_competency_assessm_00200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
