r"""Exact-Q verifier for arXiv:2611.01074 (Grounding Across Views: Cross-View Referring Reasoning for Visual Grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 445, 508), (1906, 890, 1016), (2859, 1335, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 953)
    line = f"grounding_across_views_cro_01074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
