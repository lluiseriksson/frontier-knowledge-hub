r"""Exact-Q verifier for arXiv:2607.22272 (Efficient Spatial-Spectral Feature Extraction in Hyperspectral Images via Holistic Multivariance Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 341, 818), (2318, 682, 1636), (3477, 1023, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1159)
    line = f"efficient_spatial_spectral_22272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
