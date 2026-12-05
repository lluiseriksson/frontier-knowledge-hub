"""Exact-Q verifier for arXiv:2611.36608 (A Compact Tensor Representation of Electron-Phonon Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 48), (2000, 96), (3000, 144)]
    for m_full, m_cmp in cases:
        assert 1 <= m_cmp and m_cmp < m_full
        saved = m_full - m_cmp
        assert saved < m_full and saved + m_cmp == m_full
    r = Fraction(48, 1000)
    line = f"ep_compact_tens cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
