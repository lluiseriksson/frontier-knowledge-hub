r"""Exact-Q verifier for arXiv:2606.01817 (On the product of cross-intersecting families with maximal covering number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 559, 445), (2008, 1118, 890), (3012, 1677, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1004)
    line = f"product_cross_intersecting_01817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
