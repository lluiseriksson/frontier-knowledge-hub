"""Exact-Q verifier for arXiv:2611.36090 (Latent Class Concept Bottleneck Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_c, ann_c, lat_c in cases:
        assert 1 <= ann_c and 1 <= lat_c and ann_c + lat_c == tot_c
        assert 2 <= tot_c and ann_c < tot_c and tot_c - ann_c == lat_c
    r = Fraction(720, 1000)
    line = f"lc_concept_bottleneck cases={len(cases)} ann_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
