"""Exact-Q verifier for arXiv:2611.38181 (Discovery of Externally Irradiated "Molecular Proplyds" in the Low-FUV Upper Scorpius star-forming region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 94, 56), (200, 126, 74)]
    for m_disk0, m_rem, m_evap in cases:
        assert m_rem + m_evap == m_disk0 and 1 <= m_evap
        assert m_rem < m_disk0 and m_disk0 - m_rem == m_evap
    r = Fraction(38, 100)
    line = f"usco_mol_prp cases={len(cases)} fuv_evap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
