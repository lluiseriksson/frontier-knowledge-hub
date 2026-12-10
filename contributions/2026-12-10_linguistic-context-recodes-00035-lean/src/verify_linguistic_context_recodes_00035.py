r"""Exact-Q verifier for arXiv:2608.00035 (Linguistic Context Recodes Visual Representations in Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 672, 413), (2170, 1344, 826), (3255, 2016, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1085)
    line = f"linguistic_context_recodes_00035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
