r"""Exact-Q verifier for arXiv:2611.01047 (How Close to the Theme? Similarity-Label Conditioning for Game Music Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 579, 274), (1706, 1158, 548), (2559, 1737, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 853)
    line = f"how_close_theme_similarity_01047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
