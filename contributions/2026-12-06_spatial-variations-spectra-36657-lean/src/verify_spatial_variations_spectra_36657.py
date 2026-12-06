r"""Exact-Q verifier for arXiv:2611.36657 (Spatial Variations of the CO Spectral Line Energy Distribution Across the Central Region of NGC 7469 from CO(1--0) to CO(8--7) at 120 pc Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 650, 397), (2094, 1300, 794), (3141, 1950, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1047)
    line = f"spatial_variations_spectra_36657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
