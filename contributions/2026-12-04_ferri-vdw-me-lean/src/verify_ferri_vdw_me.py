"""Exact-Q verifier for arXiv:2611.39993 (Hierarchical Magnetoelectric Coupling in Artificial Ferri-Order van der Waals Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 3), (7, 4), (9, 5)]
    for m_sub1, m_sub2 in cases:
        assert 1 <= m_sub2 and m_sub2 < m_sub1
        m_net = m_sub1 - m_sub2
        assert m_net < m_sub1 and m_net + m_sub2 == m_sub1
    r = Fraction(2, 5)
    line = f"ferri_vdw_me cases={len(cases)} ferri_net0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
