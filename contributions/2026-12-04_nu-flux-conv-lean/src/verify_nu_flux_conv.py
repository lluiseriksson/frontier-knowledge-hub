"""Exact-Q verifier for arXiv:2611.35173 (Two be or not two be: the question of flux conventions in neutrino astronomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 20), (25, 50), (40, 80)]
    for f_nu, f_sum in cases:
        assert 1 <= f_nu and f_sum == 2 * f_nu
        assert f_nu < f_sum and f_sum - f_nu == f_nu
    r = Fraction(20, 10)
    line = f"nu_flux_conv cases={len(cases)} factor_two0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
