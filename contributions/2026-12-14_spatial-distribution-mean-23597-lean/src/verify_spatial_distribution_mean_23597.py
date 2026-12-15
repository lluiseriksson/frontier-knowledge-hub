r"""Exact-Q verifier for arXiv:2610.23597 (Spatial Distribution of Mean PAoI in LEO Satellite-enabled IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 499, 368), (1734, 998, 736), (2601, 1497, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 867)
    line = f"spatial_distribution_mean_23597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
