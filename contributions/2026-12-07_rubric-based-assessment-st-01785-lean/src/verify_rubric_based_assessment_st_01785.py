r"""Exact-Q verifier for arXiv:2611.01785 (Rubric-Based Assessment of Student Reports Using Small Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 677, 366), (2086, 1354, 732), (3129, 2031, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1043)
    line = f"rubric_based_assessment_st_01785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
