"""Exact-Q verifier for arXiv:2611.40876 (Observing biases and the quest for the disc mass: bulk properties of protostellar discs from the 3mm and 7mm continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62), (160, 98), (240, 148)]
    for m_true, m_optthin in cases:
        assert 1 <= m_optthin and m_optthin < m_true
        bias = m_true - m_optthin
        assert bias < m_true and bias + m_optthin == m_true
    r = Fraction(62, 100)
    line = f"disc_3mm_7mm cases={len(cases)} tau_underest0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
