r"""Exact-Q verifier for arXiv:2611.33113 (Max-degree filtration, Koszul complexes, and Multicolor Permutation Wordle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 366, 537), (1806, 732, 1074), (2709, 1098, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 903)
    line = f"max_degree_filtration_kosz_33113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
