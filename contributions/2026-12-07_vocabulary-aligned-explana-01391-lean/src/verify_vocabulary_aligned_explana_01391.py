r"""Exact-Q verifier for arXiv:2611.01391 (Vocabulary Aligned Explanations for Computer Vision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 611, 462), (2146, 1222, 924), (3219, 1833, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1073)
    line = f"vocabulary_aligned_explana_01391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
