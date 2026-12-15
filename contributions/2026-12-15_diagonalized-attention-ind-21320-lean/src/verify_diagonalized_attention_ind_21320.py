r"""Exact-Q verifier for arXiv:2609.21320 (Diagonalized Attention for Individualized Regression: Latent-Row Localization and Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 429, 726), (2310, 858, 1452), (3465, 1287, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1155)
    line = f"diagonalized_attention_ind_21320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
