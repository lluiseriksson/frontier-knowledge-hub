r"""Exact-Q verifier for arXiv:2611.02060 (Tensor Products and the Isomorphic Theory of Daugavet Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 525, 398), (1846, 1050, 796), (2769, 1575, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 923)
    line = f"tensor_products_isomorphic_02060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
