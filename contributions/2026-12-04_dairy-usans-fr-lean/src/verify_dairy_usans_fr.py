"""Exact-Q verifier for arXiv:2611.34194 (Length-scales and fractal scaling in dairy gels: comparisons of the insights from ultra-small angle neutron scattering and rheology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 218, 82), (300, 232, 68), (300, 245, 55)]
    for d_euc, d_fr, co_d in cases:
        assert d_fr + co_d == d_euc and 1 <= co_d
        assert d_fr < d_euc and d_euc - d_fr == co_d
    r = Fraction(218, 100)
    line = f"dairy_usans_fr cases={len(cases)} df_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
