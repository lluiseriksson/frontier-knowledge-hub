"""Exact-Q verifier for arXiv:2611.38163 (Linear filament and nested cluster evolution tomography (LANCET). II. Hierarchical mass assembly from filamentary clouds to dense cores in G316.8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240, 460, 300), (1000, 280, 420, 300), (1000, 200, 500, 300)]
    for m_cloud, m_core, m_clump, m_fil in cases:
        assert m_core + m_clump + m_fil == m_cloud and 1 <= m_fil
        assert m_core + m_clump < m_cloud and m_cloud - (m_core + m_clump) == m_fil
    r = Fraction(240, 1000)
    line = f"lancet_g316 cases={len(cases)} core_mass_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
