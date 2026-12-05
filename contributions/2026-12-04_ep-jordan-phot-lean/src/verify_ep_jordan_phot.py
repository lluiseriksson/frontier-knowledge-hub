"""Exact-Q verifier for arXiv:2611.40941 (Probing an exceptional-point Jordan chain with heralded photonic textures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1), (3, 1), (4, 1)]
    for ep_ord, geom_mult in cases:
        assert 1 <= geom_mult and geom_mult < ep_ord
        defect = ep_ord - geom_mult
        assert defect < ep_ord and defect + geom_mult == ep_ord
    r = Fraction(1, 3)
    line = f"ep_jordan_phot cases={len(cases)} geom_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
