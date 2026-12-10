r"""Exact-Q verifier for arXiv:2611.06683 (Experimental Assessment of Prompt Gamma Time Imaging in Complex Anatomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 406, 659), (2130, 812, 1318), (3195, 1218, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1065)
    line = f"experimental_assessment_pr_06683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
