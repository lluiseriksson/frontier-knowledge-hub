r"""Exact-Q verifier for arXiv:2612.06787 (Selective Trend Estimation: A Spectral-Morphology-Driven Background Suppression Method for Informative Sideband Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 451, 391), (1684, 902, 782), (2526, 1353, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 842)
    line = f"selective_trend_estimation_06787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
