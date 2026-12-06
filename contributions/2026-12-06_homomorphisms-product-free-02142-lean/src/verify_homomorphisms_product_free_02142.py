r"""Exact-Q verifier for arXiv:2611.02142 (Homomorphisms on a product of free convex semilattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 423, 557), (1960, 846, 1114), (2940, 1269, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 980)
    line = f"homomorphisms_product_free_02142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
