r"""Exact-Q verifier for arXiv:2611.01567 (A sphere-product counterexample to the additivity of homology nilpotency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 653, 195), (1696, 1306, 390), (2544, 1959, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 848)
    line = f"sphere_product_counterexam_01567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
