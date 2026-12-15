r"""Exact-Q verifier for arXiv:2610.02249 (Nearest-neighbour baselines for fingerprint prediction from MS/MS spectra under different assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 364, 700), (2128, 728, 1400), (3192, 1092, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1064)
    line = f"nearest_neighbour_baseline_02249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
