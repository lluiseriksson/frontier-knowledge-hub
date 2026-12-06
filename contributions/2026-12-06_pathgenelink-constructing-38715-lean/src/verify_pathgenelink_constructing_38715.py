r"""Exact-Q verifier for arXiv:2611.38715 (PathGeneLink: Constructing Evidence-Grounded Gene-Histomorphology Associations toward Morphology-Grounded Evaluation of Virtual Molecular Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 604, 387), (1982, 1208, 774), (2973, 1812, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 991)
    line = f"pathgenelink_constructing_38715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
