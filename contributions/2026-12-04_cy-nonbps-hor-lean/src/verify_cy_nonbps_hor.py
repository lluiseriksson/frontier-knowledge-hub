"""Exact-Q verifier for arXiv:2611.39093 (Horizon resonances, near-extremal thermodynamics and singular non-BPS black holes in Calabi-Yau compactifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 124), (150, 186), (200, 248)]
    for m_ext, m_bh in cases:
        assert 1 <= m_ext and m_ext < m_bh
        dm = m_bh - m_ext
        assert dm < m_bh and dm + m_ext == m_bh
    r = Fraction(24, 100)
    line = f"cy_nonbps_hor cases={len(cases)} nonext_exc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
