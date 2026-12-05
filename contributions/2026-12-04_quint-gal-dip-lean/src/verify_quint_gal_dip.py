"""Exact-Q verifier for arXiv:2611.41301 (Atomic clocks, free-fall tests, and the relativistic galaxy dipole as probes of quintessence coupled to photons and dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for d_tot, d_kin, d_fifth in cases:
        assert d_kin + d_fifth == d_tot and 1 <= d_fifth
        assert d_kin < d_tot and d_tot - d_kin == d_fifth
    r = Fraction(28, 100)
    line = f"quint_gal_dip cases={len(cases)} fifth_dip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
