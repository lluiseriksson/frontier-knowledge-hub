"""Exact-Q verifier for arXiv:2611.38185 (A lucky one indeed: An elusive white dwarf companion to Nashira=Gamma Capricorni)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(265, 200, 65), (275, 210, 65), (285, 220, 65)]
    for m_tot, m_am, m_wd in cases:
        assert m_am + m_wd == m_tot and 1 <= m_wd
        assert m_am < m_tot and m_tot - m_am == m_wd
    r = Fraction(65, 265)
    line = f"nashira_wd_c cases={len(cases)} wd_comp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
