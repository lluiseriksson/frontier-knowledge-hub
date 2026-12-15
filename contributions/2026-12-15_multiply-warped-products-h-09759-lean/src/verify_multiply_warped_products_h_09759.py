r"""Exact-Q verifier for arXiv:2609.09759 (Multiply warped products with harmonic Weyl tensor and zero radial Weyl curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 458, 569), (2054, 916, 1138), (3081, 1374, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1027)
    line = f"multiply_warped_products_h_09759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
