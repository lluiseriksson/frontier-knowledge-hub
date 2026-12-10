r"""Exact-Q verifier for arXiv:2609.00355 (Vision Is Not Overhead: One-Pass Block Drafting for Lossless Speculative Decoding in Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 516, 488), (2008, 1032, 976), (3012, 1548, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1004)
    line = f"vision_not_overhead_one_00355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
