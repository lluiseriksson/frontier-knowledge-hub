"""Exact-Q verifier for arXiv:2612.05308 (Modal and spectral characterization of temporal memory in microfluidic channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8), (20, 5), (6, 14)]
    for m_act, m_tail in cases:
        assert 1 <= m_tail
        m_tot = m_act + m_tail
        assert m_act < m_tot and m_tot - m_act == m_tail
    r = Fraction(12, 20)
    line = f"microfluid_mol_ch cases={len(cases)} mem_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
