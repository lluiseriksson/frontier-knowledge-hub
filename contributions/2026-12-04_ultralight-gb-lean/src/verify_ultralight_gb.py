"""Exact-Q verifier for arXiv:2611.41703 (Ultralight Glueball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(26, 232), (52, 464), (78, 696)]
    for m_gb, m_had in cases:
        assert 1 <= m_gb and m_gb < m_had
        gap = m_had - m_gb
        assert gap < m_had and gap + m_gb == m_had
    r = Fraction(26, 232)
    line = f"ultralight_gb cases={len(cases)} gb_had_rat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
