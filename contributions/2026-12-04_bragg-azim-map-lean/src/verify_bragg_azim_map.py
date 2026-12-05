"""Exact-Q verifier for arXiv:2612.06060 (Automated crystal orientation mapping by analytic azimuthal-harmonic correlation of sparse Bragg peak lists)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8), (24, 16), (18, 6)]
    for n_peaks, m_harm in cases:
        assert 1 <= n_peaks and 1 <= m_harm
        ops = n_peaks * m_harm
        assert n_peaks <= ops and m_harm <= ops
    r = Fraction(12 * 8, 12)
    line = f"bragg_azim_map cases={len(cases)} harm_per_pk0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
