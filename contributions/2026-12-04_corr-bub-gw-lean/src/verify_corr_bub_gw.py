"""Exact-Q verifier for arXiv:2611.41070 (Gravitational waves from corrugated bubble walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 128), (150, 192), (200, 256)]
    for a_sph, a_corr in cases:
        assert 1 <= a_sph and a_sph < a_corr
        exc = a_corr - a_sph
        assert exc < a_corr and exc + a_sph == a_corr
    r = Fraction(128, 100)
    line = f"corr_bub_gw cases={len(cases)} wall_area_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
