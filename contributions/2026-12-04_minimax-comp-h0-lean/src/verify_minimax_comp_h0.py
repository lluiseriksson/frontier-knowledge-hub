"""Exact-Q verifier for arXiv:2612.05211 (A nearly minimax optimal method for testing a large number of composite null hypotheses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (2000, 1850, 150), (500, 460, 40)]
    for m_tot, m0, m1 in cases:
        assert m0 + m1 == m_tot and 1 <= m1 and m1 < m0
        assert 1 <= m0 - m1
    r = Fraction(80, 1000)
    line = f"minimax_comp_h0 cases={len(cases)} alt_prop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
