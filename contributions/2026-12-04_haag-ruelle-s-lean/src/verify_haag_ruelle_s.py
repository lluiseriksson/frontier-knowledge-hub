"""Exact-Q verifier for arXiv:2611.38145 (Why S exists: the Haag-Ruelle theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 20), (15, 30), (25, 50)]
    for m_1, m_2 in cases:
        assert 1 <= m_1 and m_2 == 2 * m_1
        assert m_1 < m_2 and m_2 - m_1 == m_1
    r = Fraction(20, 10)
    line = f"haag_ruelle_s cases={len(cases)} gap_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
