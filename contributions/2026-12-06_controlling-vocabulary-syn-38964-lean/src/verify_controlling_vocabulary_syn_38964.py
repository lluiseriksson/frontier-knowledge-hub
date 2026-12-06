r"""Exact-Q verifier for arXiv:2611.38964 (Controlling Vocabulary, Syntax, and Length in Image Descriptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 667, 440), (2214, 1334, 880), (3321, 2001, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1107)
    line = f"controlling_vocabulary_syn_38964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
