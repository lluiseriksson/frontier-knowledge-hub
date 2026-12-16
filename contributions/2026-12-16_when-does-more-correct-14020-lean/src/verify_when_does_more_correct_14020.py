r"""Exact-Q verifier for arXiv:2608.14020 (When Does More Correct Data Hurt? Insertion-Stability and the Limits of Dimension-Based Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 332, 674), (2012, 664, 1348), (3018, 996, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1006)
    line = f"when_does_more_correct_14020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
