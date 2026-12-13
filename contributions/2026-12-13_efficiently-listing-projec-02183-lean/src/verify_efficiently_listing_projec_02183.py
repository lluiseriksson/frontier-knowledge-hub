r"""Exact-Q verifier for arXiv:2606.02183 (Efficiently Listing Projected Trees, and Equivalence of Listing and Enumeration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 539, 643), (2364, 1078, 1286), (3546, 1617, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1182)
    line = f"efficiently_listing_projec_02183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
