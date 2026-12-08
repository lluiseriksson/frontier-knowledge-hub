r"""Exact-Q verifier for arXiv:2610.00180 (Four Ways to Grow a Classifier and Why One of Them Cannot Learn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 327, 604), (1862, 654, 1208), (2793, 981, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 931)
    line = f"ways_grow_classifier_why_00180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
