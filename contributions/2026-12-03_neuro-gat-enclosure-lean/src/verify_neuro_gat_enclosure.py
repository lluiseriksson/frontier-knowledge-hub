"""Exact-Q verifier for arXiv:2612.02691 (Interpretable neuroimaging graph attention convex enclosure)."""
import hashlib
from fractions import Fraction

def main():
    alphas = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    rois = [Fraction(-2, 5), Fraction(4, 5), Fraction(1, 5)]
    agg = sum(a * f for a, f in zip(alphas, rois))
    assert min(rois) <= agg <= max(rois)
    line = f"agg={agg} range=[{min(rois)},{max(rois)}]"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
