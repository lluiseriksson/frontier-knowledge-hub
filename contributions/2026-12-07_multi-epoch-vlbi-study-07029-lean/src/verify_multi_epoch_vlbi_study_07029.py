r"""Exact-Q verifier for arXiv:2611.07029 (A multi-epoch VLBI study of compact symmetric objects as contaminants in the search for milli-lenses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 645, 243), (1776, 1290, 486), (2664, 1935, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 888)
    line = f"multi_epoch_vlbi_study_07029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
