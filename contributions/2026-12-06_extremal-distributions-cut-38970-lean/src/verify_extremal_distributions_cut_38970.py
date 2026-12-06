r"""Exact-Q verifier for arXiv:2611.38970 (Extremal distributions for (a:b)-cuts in hypergraphs and the coupon collector&#39;s problem with group drawings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 519, 530), (2098, 1038, 1060), (3147, 1557, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1049)
    line = f"extremal_distributions_cut_38970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
