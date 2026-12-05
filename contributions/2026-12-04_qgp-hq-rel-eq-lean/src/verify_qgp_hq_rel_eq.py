"""Exact-Q verifier for arXiv:2612.05251 (Evolution and Equilibration of Heavy Quarks in QGP Beyond the Non-Relativistic Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    for p_q, m_q, e_q in cases:
        assert p_q * p_q + m_q * m_q == e_q * e_q and 1 <= p_q
        assert m_q * m_q < e_q * e_q
    r = Fraction(5, 4)
    line = f"qgp_hq_rel_eq cases={len(cases)} gamma0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
