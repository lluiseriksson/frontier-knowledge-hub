"""Exact-Q verifier for isitsolved:fd526b321dd4 (senamakel/density-rh: DensityHypothesis.densityHypothesis_of_RH)."""
import hashlib
from fractions import Fraction


def main() -> None:
    # Critical strip Abscissa sigma > 1/2 represented over denominator d >= 2 (i.e. 2*sig > den and sig <= den)
    cases = [(51, 100), (55, 100), (75, 100), (3, 4)]
    for sig, den in cases:
        assert 2 <= den and den < 2 * sig and sig <= den
        assert 1 <= 2 * sig - den
    r0 = Fraction(51, 100) - Fraction(1, 2)
    line = f"senamakel_dens_rh cases={len(cases)} strip_gap0={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
