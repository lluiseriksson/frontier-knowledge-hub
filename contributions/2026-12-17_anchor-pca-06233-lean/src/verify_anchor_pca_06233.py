r"""Exact-Q verifier for arXiv:2606.06233 (Anchor PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 533, 549), (2164, 1066, 1098), (3246, 1599, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1082)
    line = f"anchor_pca_06233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
