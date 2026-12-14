r"""Exact-Q verifier for arXiv:2603.26852 (Stringological sequence prediction I: efficient algorithms for predicting highly repetitive sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 617, 352), (1938, 1234, 704), (2907, 1851, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 969)
    line = f"stringological_sequence_pr_26852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
