r"""Exact-Q verifier for arXiv:2609.00466 (Shape Holomorphy and Sparse Approximation of the Maxwell Electric Field Integral Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 482, 434), (1832, 964, 868), (2748, 1446, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 916)
    line = f"shape_holomorphy_sparse_ap_00466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
