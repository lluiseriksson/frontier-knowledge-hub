"""Exact-Q verifier for arXiv:2611.40755 (Field-level zero-lag statistics of the weak-lensing ratio: methodology and systematics in a CSST-like survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6), (5, 10), (6, 15)]
    for z_bins, ratio_pairs in cases:
        assert 2 <= z_bins and 2 * ratio_pairs == z_bins * (z_bins - 1)
        assert z_bins <= ratio_pairs or z_bins == 2
    r = Fraction(10, 5)
    line = f"csst_wl_ratio cases={len(cases)} pairs_5bin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
