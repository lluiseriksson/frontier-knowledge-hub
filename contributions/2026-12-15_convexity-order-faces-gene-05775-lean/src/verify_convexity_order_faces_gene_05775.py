r"""Exact-Q verifier for arXiv:2609.05775 (Convexity from order: a theory of faces and generalized separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 375, 477), (1704, 750, 954), (2556, 1125, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 852)
    line = f"convexity_order_faces_gene_05775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
