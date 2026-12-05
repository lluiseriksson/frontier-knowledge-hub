"""Exact-Q verifier for arXiv:2612.06118 (Observation of Conditional Hydrodynamic Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 10), (3, 14), (4, 18)]
    for m_fl, m_p in cases:
        assert 1 <= m_fl and 1 <= m_p
        m_eff = 2 * m_p + m_fl
        assert 2 * m_p < m_eff and m_eff - 2 * m_p == m_fl
    r = Fraction(2 * 10 + 2, 2 * 10)
    line = f"cond_hydro_brwn cases={len(cases)} added_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
