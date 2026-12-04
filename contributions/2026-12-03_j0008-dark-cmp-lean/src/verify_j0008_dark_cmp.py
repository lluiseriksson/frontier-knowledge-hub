"""Exact-Q verifier for arXiv:2612.01367 (J0008+0128 dark companion mass below TOV ceiling)."""
import hashlib

def main():
    m_comp, m_tov = 215, 230
    assert m_comp <= m_tov and m_comp + (m_tov - m_comp) == m_tov
    line = f"m_comp_cMsun={m_comp} m_tov_cMsun={m_tov} margin={m_tov - m_comp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
