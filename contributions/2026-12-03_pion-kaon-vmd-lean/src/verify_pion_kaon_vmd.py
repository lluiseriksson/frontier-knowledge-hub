#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02880 (Pion and Kaon VMD form factors & radii)."""
import hashlib
from fractions import Fraction

def vmd_f(m_sq: Fraction, q_sq: Fraction) -> Fraction:
    return m_sq / (m_sq + q_sq)

def main() -> None:
    # Effective vector poles (GeV^2): m_rho^2 ~ 0.60, m_phi^2 ~ 1.04
    m_pi_pole = Fraction(60, 100)
    m_k_pole = Fraction(104, 100)
    r2_pi = Fraction(6, 1) / m_pi_pole
    r2_k = Fraction(6, 1) / m_k_pole
    assert r2_k < r2_pi
    prev_pi = Fraction(2, 1)
    for q in range(0, 10):
        q2 = Fraction(q, 2)
        fp = vmd_f(m_pi_pole, q2)
        fk = vmd_f(m_k_pole, q2)
        assert Fraction(0, 1) < fp <= Fraction(1, 1)
        assert fp <= prev_pi
        if q > 0:
            assert fp < fk
        prev_pi = fp
    lines = [f"r2_pi={r2_pi} r2_k={r2_k} F_pi(1)={vmd_f(m_pi_pole, Fraction(1,1))} F_K(1)={vmd_f(m_k_pole, Fraction(1,1))}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
