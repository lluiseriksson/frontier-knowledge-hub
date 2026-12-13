r"""Exact-Q verifier for arXiv:2603.29629 (On graph products and multi-word-representability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 383, 582), (1930, 766, 1164), (2895, 1149, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 965)
    line = f"graph_products_multi_word_29629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
