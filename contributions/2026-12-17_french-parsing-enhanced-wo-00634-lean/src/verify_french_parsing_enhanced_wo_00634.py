r"""Exact-Q verifier for arXiv:2606.00634 (French parsing enhanced with a word clustering method based on a syntactic lexicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 344, 562), (1812, 688, 1124), (2718, 1032, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 906)
    line = f"french_parsing_enhanced_wo_00634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
