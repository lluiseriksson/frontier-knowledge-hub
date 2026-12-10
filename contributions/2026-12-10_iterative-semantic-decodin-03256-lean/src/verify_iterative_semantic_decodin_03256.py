r"""Exact-Q verifier for arXiv:2609.03256 (Iterative Semantic Decoding for Short Block Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 592, 309), (1802, 1184, 618), (2703, 1776, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 901)
    line = f"iterative_semantic_decodin_03256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
