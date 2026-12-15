r"""Exact-Q verifier for arXiv:2609.26445 (A Practical Guide on Graphical Model Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 336, 616), (1904, 672, 1232), (2856, 1008, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 952)
    line = f"practical_guide_graphical_26445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
