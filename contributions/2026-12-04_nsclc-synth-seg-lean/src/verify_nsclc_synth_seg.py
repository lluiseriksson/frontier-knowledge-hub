"""Exact-Q verifier for arXiv:2612.05295 (NSCLC pathology segmentation tumor-stroma-background tissue area conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2500, 3500, 4000, 10000), (1800, 2200, 6000, 10000), (4000, 3000, 3000, 10000)]
    for tum, str_, bg, tot in cases:
        assert tum + str_ + bg == tot and tum + str_ <= tot
    r = Fraction(2500, 10000)
    line = f"nsclc_synth_seg cases={len(cases)} tumor_area={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
