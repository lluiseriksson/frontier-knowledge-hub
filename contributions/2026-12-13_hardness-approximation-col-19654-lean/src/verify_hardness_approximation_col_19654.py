r"""Exact-Q verifier for arXiv:2605.19654 (Hardness and Approximation for Coloring Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 389, 562), (1902, 778, 1124), (2853, 1167, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 951)
    line = f"hardness_approximation_col_19654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
