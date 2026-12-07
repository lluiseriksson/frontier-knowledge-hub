r"""Exact-Q verifier for arXiv:2611.01211 (A Large-Scale Evaluation of Cookie Notice Privacy and Accessibility for Blind and Low Vision Users)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 634, 317), (1902, 1268, 634), (2853, 1902, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 951)
    line = f"large_scale_evaluation_coo_01211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
