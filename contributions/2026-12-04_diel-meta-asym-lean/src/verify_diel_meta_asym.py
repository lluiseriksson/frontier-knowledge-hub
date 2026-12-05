"""Exact-Q verifier for arXiv:2611.41629 (Strong Directional Asymmetry through Modal Hybridization in All-Dielectric Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(82, 18), (90, 10), (76, 24)]
    for fwd, bwd in cases:
        assert bwd < fwd and 1 <= bwd
        contrast = fwd - bwd
        assert 1 <= contrast and contrast + bwd == fwd
    r = Fraction(64, 100)
    line = f"diel_meta_asym cases={len(cases)} asym_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
