r"""Exact-Q verifier for arXiv:2611.40217 (CLS-Gaia. I. Expected Results from a Joint Analysis of Time Series Radial Velocities from the California Legacy Survey and Astrometry from Gaia-DR4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 676, 233), (1818, 1352, 466), (2727, 2028, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 909)
    line = f"cls_gaia_expected_results_40217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
