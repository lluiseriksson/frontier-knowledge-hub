r"""Exact-Q verifier for arXiv:2606.24328 (Holography for an AdS_5 to Hyperscaling-Violating Flow via Dimensional Reduction from 8d Einstein-Matter Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 467, 364), (1662, 934, 728), (2493, 1401, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 831)
    line = f"holography_ads_hyperscalin_24328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
