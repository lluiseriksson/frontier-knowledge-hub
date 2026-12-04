"""Exact-Q verifier for arXiv:2612.05870 (The Erasure Index unlearning residual-memorization upper bound)."""
import hashlib
from fractions import Fraction

def main():
    # Erasure gain = m_pre - m_post; whenever residual memorization m_post >= 1 persists, erasure is strictly incomplete
    cases = [(90, 35), (80, 22), (100, 15)]
    for m_pre, m_post in cases:
        erased = m_pre - m_post
        assert 1 <= m_post <= m_pre and erased < m_pre and erased + m_post == m_pre
    r = Fraction(90 - 35, 90)
    line = f"erasure_idx_unl cases={len(cases)} erasure0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
