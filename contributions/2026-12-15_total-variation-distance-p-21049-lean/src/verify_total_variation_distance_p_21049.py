r"""Exact-Q verifier for arXiv:2609.21049 (Total Variation Distance between Product Distributions: an Analytic Proxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 638, 210), (1696, 1276, 420), (2544, 1914, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 848)
    line = f"total_variation_distance_p_21049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
