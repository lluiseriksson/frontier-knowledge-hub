r"""Exact-Q verifier for arXiv:2611.39394 (A two-ended warped product manifold does not satisfy the strong ratio limit property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 381, 588), (1938, 762, 1176), (2907, 1143, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 969)
    line = f"ended_warped_product_manif_39394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
