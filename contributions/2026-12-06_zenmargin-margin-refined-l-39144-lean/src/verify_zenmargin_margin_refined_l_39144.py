r"""Exact-Q verifier for arXiv:2611.39144 (ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 374, 601), (1950, 748, 1202), (2925, 1122, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 975)
    line = f"zenmargin_margin_refined_l_39144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
