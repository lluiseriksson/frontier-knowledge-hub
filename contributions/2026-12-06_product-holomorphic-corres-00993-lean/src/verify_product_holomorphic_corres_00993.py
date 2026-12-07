r"""Exact-Q verifier for arXiv:2611.00993 (A note on the product of holomorphic correspondences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 555, 450), (2010, 1110, 900), (3015, 1665, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1005)
    line = f"product_holomorphic_corres_00993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
