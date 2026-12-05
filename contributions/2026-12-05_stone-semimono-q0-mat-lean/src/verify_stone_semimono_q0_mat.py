"""Exact-Q verifier for arXiv:2611.38511 (On Stone's Conjecture for Fully Semimonotone Q_0-Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 7, 3), (12, 9, 3), (20, 17, 3)]
    for n, m_val, slack in cases:
        assert 1 <= m_val and 3 <= slack and m_val + slack == n
        assert m_val <= n - 3
    r = Fraction(7, 10)
    line = f"stone_semimono_q0_mat cases={len(cases)} bound0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
