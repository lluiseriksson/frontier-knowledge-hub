"""Exact-Q verifier for arXiv:2612.01425 (MACE mu -> e + a lepton-flavor-violating axion kinematic phase-space threshold)."""
import hashlib

def main():
    # Scaled in keV: m_mu = 105658, m_e = 511, m_a = 80000
    m_mu, m_e, m_a = 105658, 511, 80000
    q_val = m_mu - (m_e + m_a)
    assert m_e + m_a < m_mu and q_val == 25147 > 0
    line = f"m_mu={m_mu} m_e={m_e} m_a={m_a} q_keV={q_val}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
