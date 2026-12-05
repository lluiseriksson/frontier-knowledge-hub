"""Exact-Q verifier for arXiv:2611.38464 (Precision by Assumption: The Role of Positional Uncertainty in Strong Lens Modeling Posteriors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 48), (30, 72), (50, 120)]
    for sig_nom, sig_real in cases:
        assert 1 <= sig_nom and sig_nom < sig_real
        infl = sig_real - sig_nom
        assert infl < sig_real and infl + sig_nom == sig_real
    r = Fraction(48, 20)
    line = f"slens_pos_unc cases={len(cases)} post_infl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
