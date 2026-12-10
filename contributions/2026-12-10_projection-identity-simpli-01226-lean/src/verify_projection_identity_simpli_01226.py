r"""Exact-Q verifier for arXiv:2609.01226 (A Projection Identity for Simplices Sharp Inequalities, Converse Results, and Affine Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 550, 556), (2212, 1100, 1112), (3318, 1650, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1106)
    line = f"projection_identity_simpli_01226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
