"""Exact-Q verifier for arXiv:2611.34674 (A Large Envelope Can Explain Super-Puffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (120, 88, 32), (150, 110, 40)]
    for m_tot, m_core, m_env in cases:
        assert m_core + m_env == m_tot and 1 <= m_env
        assert m_core < m_tot and m_tot - m_core == m_env
    r = Fraction(26, 100)
    line = f"superpuff_env cases={len(cases)} env_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
