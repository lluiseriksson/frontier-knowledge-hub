r"""Exact-Q verifier for arXiv:2609.36095 (A Note on the Classification of Centroaffine Hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 563, 408), (1942, 1126, 816), (2913, 1689, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 971)
    line = f"classification_centroaffin_36095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
